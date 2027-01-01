-- Văn Du Huế — Lược đồ cơ sở dữ liệu PostgreSQL + PostGIS + pgvector (khởi tạo)
-- Căn cứ: SRS 1.0 mục 7, docs/contracts/p1.md, tongthe.md mục 3 và quyết định chốt 01/01/2027.
-- Nguyên tắc:
--   1. Khóa ổn định là ID (D01..D10, H01..H05), không dùng tên hay tọa độ làm khóa.
--   2. Không lưu tọa độ GPS cá nhân của khách trong bất kỳ bảng nào.
--   3. Tách dữ liệu lễ hội thường niên khỏi từng kỳ cụ thể theo năm (2027).
--   4. Chỉ bản ghi có status = 'approved' mới được hiển thị công khai và cấp cho Agent.
--   5. Tuyến nội khu D01 tạm gắn is_simulated = TRUE / verification_status = 'simulated' cho tới khi xác minh thực địa.

CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS vector;

-- 1. Địa điểm (di tích, đền, chùa, lễ hội)
CREATE TABLE IF NOT EXISTS places (
    id              VARCHAR(32) PRIMARY KEY,            -- D01..D10, H01..H05
    name            VARCHAR(255) NOT NULL,
    name_normalized VARCHAR(255) NOT NULL,              -- Phục vụ tìm không dấu (M2)
    alt_names       TEXT[] NOT NULL DEFAULT '{}',
    type            VARCHAR(32) NOT NULL CHECK (type IN ('monument', 'temple', 'pagoda', 'festival')),
    area            VARCHAR(128),
    address         TEXT,
    lat             DOUBLE PRECISION NOT NULL CHECK (lat BETWEEN -90 AND 90),
    lng             DOUBLE PRECISION NOT NULL CHECK (lng BETWEEN -180 AND 180),
    geom            GEOGRAPHY(POINT, 4326),
    topics          TEXT[] NOT NULL DEFAULT '{}',       -- ví dụ: {'history', 'architecture'}
    summary         TEXT,
    detail          TEXT,
    open_hours      TEXT,
    ticket_fee_vnd  INTEGER CHECK (ticket_fee_vnd IS NULL OR ticket_fee_vnd >= 0), -- NULL = chưa rõ (không coi là 0đ)
    duration_minutes INTEGER CHECK (duration_minutes IS NULL OR duration_minutes > 0),
    is_simulated    BOOLEAN NOT NULL DEFAULT FALSE,
    status          VARCHAR(24) NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'pending_review', 'approved', 'rejected', 'revoked')),
    author          VARCHAR(128),
    reviewer        VARCHAR(128),
    checked_at      TIMESTAMPTZ,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_places_type_status ON places (type, status);
CREATE INDEX IF NOT EXISTS idx_places_area_status ON places (area, status);
CREATE INDEX IF NOT EXISTS idx_places_name_norm ON places (name_normalized);
CREATE INDEX IF NOT EXISTS idx_places_geom ON places USING GIST (geom);

-- 2. Nguồn tài liệu có thẩm quyền & dữ kiện (Claim / Source)
CREATE TABLE IF NOT EXISTS sources (
    id              VARCHAR(64) PRIMARY KEY,
    place_id        VARCHAR(32) REFERENCES places(id) ON DELETE CASCADE,
    claim_type      VARCHAR(32) NOT NULL DEFAULT 'fact' CHECK (claim_type IN ('fact', 'legend', 'belief', 'operation')),
    title           TEXT NOT NULL,
    publisher       VARCHAR(255) NOT NULL,
    url             TEXT NOT NULL,
    excerpt         TEXT,
    status          VARCHAR(24) NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'pending_review', 'approved', 'rejected', 'revoked')),
    has_conflict    BOOLEAN NOT NULL DEFAULT FALSE,     -- Xung đột giữa hai nguồn => tạm ẩn khỏi AI/lịch
    author          VARCHAR(128),
    reviewer        VARCHAR(128),
    checked_at      TIMESTAMPTZ,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_sources_place_status ON sources (place_id, status);

-- 2b. Phân đoạn tri thức & vector nhúng phục vụ RAG (pgvector — Hoàng Minh + Cao + Bách)
-- Ghi chú: kích thước vector mặc định 1536; chỉnh lại khớp model embedding khi chốt nhà cung cấp LLM.
CREATE TABLE IF NOT EXISTS source_chunks (
    id              VARCHAR(64) PRIMARY KEY,
    source_id       VARCHAR(64) NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
    place_id        VARCHAR(32) NOT NULL REFERENCES places(id) ON DELETE CASCADE,
    topic           VARCHAR(32) NOT NULL DEFAULT 'history' CHECK (topic IN ('history', 'architecture', 'festival', 'general')),
    depth           VARCHAR(32) NOT NULL DEFAULT 'summary' CHECK (depth IN ('summary', 'detail')),
    content         TEXT NOT NULL,
    embedding       vector(1536),
    status          VARCHAR(24) NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'pending_review', 'approved', 'rejected', 'revoked')),
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_source_chunks_place_topic_status ON source_chunks (place_id, topic, depth, status);
CREATE INDEX IF NOT EXISTS idx_source_chunks_embedding_hnsw
    ON source_chunks USING hnsw (embedding vector_cosine_ops);

-- 3. Tư liệu ảnh biên tập sẵn (chỉ hiện khi có quyền sử dụng)
CREATE TABLE IF NOT EXISTS media_assets (
    id                VARCHAR(64) PRIMARY KEY,
    place_id          VARCHAR(32) NOT NULL REFERENCES places(id) ON DELETE CASCADE,
    url               TEXT NOT NULL,
    caption           TEXT,
    author_credit     VARCHAR(255),
    license_type      VARCHAR(128),
    permission_status VARCHAR(24) NOT NULL DEFAULT 'missing' CHECK (permission_status IN ('cleared', 'missing', 'restricted')),
    status            VARCHAR(24) NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'pending_review', 'approved', 'rejected', 'revoked')),
    checked_at        TIMESTAMPTZ,
    created_at        TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_media_place ON media_assets (place_id, status);

-- 4. Kỳ lễ hội theo năm (M4 — tách riêng kỳ thường lệ và xác nhận năm 2027)
CREATE TABLE IF NOT EXISTS festival_occurrences (
    id                   VARCHAR(64) PRIMARY KEY,
    place_id             VARCHAR(32) NOT NULL REFERENCES places(id) ON DELETE CASCADE,
    year                 INTEGER NOT NULL,
    calendar_type        VARCHAR(32) NOT NULL DEFAULT 'lunar' CHECK (calendar_type IN ('lunar', 'solar', 'mixed')),
    period_note          TEXT,                          -- Mô tả kỳ thường lệ có nguồn
    confirmed_start_date DATE,                          -- NULL nếu chưa công bố lịch năm đó
    confirmed_end_date   DATE,
    schedule_status      VARCHAR(24) NOT NULL DEFAULT 'unconfirmed' CHECK (schedule_status IN ('confirmed', 'postponed', 'unconfirmed')),
    activities           TEXT,
    significance         TEXT,
    source_id            VARCHAR(64) REFERENCES sources(id),
    status               VARCHAR(24) NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'pending_review', 'approved', 'rejected', 'revoked')),
    checked_at           TIMESTAMPTZ,
    UNIQUE (place_id, year)
);

-- 5. Điểm dừng nội khu trong một di tích (D01) & nút ra EXIT (L1, L2, G2)
CREATE TABLE IF NOT EXISTS tour_stops (
    place_id              VARCHAR(32) NOT NULL REFERENCES places(id) ON DELETE CASCADE,
    id                    VARCHAR(32) NOT NULL,         -- S1..S5, EXIT
    name                  VARCHAR(255) NOT NULL,
    order_index           INTEGER NOT NULL DEFAULT 0,
    visit_minutes         INTEGER NOT NULL DEFAULT 0 CHECK (visit_minutes >= 0),
    is_exit               BOOLEAN NOT NULL DEFAULT FALSE,
    summary_history       TEXT,
    detail_history        TEXT,
    summary_architecture  TEXT,
    detail_architecture   TEXT,
    invite_prompt         TEXT,                         -- Lời mời đọc chuyện (G3)
    next_stop_id          VARCHAR(32),
    source_id             VARCHAR(64) REFERENCES sources(id),
    is_simulated          BOOLEAN NOT NULL DEFAULT FALSE,
    status                VARCHAR(24) NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'pending_review', 'approved', 'rejected', 'revoked')),
    PRIMARY KEY (place_id, id)
);

-- 6. Cạnh đường đi bộ có hướng trong nội khu (L1, G2, L3)
CREATE TABLE IF NOT EXISTS site_paths (
    place_id            VARCHAR(32) NOT NULL,
    from_stop_id        VARCHAR(32) NOT NULL,
    to_stop_id          VARCHAR(32) NOT NULL,
    walk_minutes        INTEGER NOT NULL CHECK (walk_minutes > 0),
    direction_note      TEXT,
    verification_status VARCHAR(24) NOT NULL DEFAULT 'simulated' CHECK (verification_status IN ('verified', 'simulated')),
    source_id           VARCHAR(64) REFERENCES sources(id),
    PRIMARY KEY (place_id, from_stop_id, to_stop_id),
    FOREIGN KEY (place_id, from_stop_id) REFERENCES tour_stops(place_id, id) ON DELETE CASCADE,
    FOREIGN KEY (place_id, to_stop_id) REFERENCES tour_stops(place_id, id) ON DELETE CASCADE
);

-- 7. Phiên tham quan của khách (cách ly theo session_id, không lưu GPS khách)
CREATE TABLE IF NOT EXISTS tour_sessions (
    id                VARCHAR(64) PRIMARY KEY,
    place_id          VARCHAR(32) NOT NULL REFERENCES places(id),
    mode              VARCHAR(16) NOT NULL CHECK (mode IN ('onsite', 'remote')),
    guidance_state    VARCHAR(16) NOT NULL DEFAULT 'active' CHECK (guidance_state IN ('active', 'paused', 'stopped')),
    current_stop_id   VARCHAR(32) NOT NULL,
    visited_stop_ids  TEXT[] NOT NULL DEFAULT '{}',
    dismissed_prompts TEXT[] NOT NULL DEFAULT '{}',     -- Tránh lặp lời mời đã bỏ qua (G3)
    preferred_topic   VARCHAR(32) NOT NULL DEFAULT 'history' CHECK (preferred_topic IN ('history', 'architecture')),
    preferred_depth   VARCHAR(32) NOT NULL DEFAULT 'summary' CHECK (preferred_depth IN ('summary', 'detail')),
    active_itinerary  JSONB,
    trip_version      INTEGER NOT NULL DEFAULT 1,
    created_at        TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at        TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    FOREIGN KEY (place_id, current_stop_id) REFERENCES tour_stops(place_id, id)
);

-- 8. Nhận xét khách đã kiểm duyệt (mặc định tách khỏi sources lịch sử, P1 mở rộng)
CREATE TABLE IF NOT EXISTS reviews (
    id          VARCHAR(64) PRIMARY KEY,
    place_id    VARCHAR(32) NOT NULL REFERENCES places(id) ON DELETE CASCADE,
    body        TEXT NOT NULL,
    rating      INTEGER CHECK (rating IS NULL OR rating BETWEEN 1 AND 5),
    status      VARCHAR(24) NOT NULL DEFAULT 'pending_review' CHECK (status IN ('pending_review', 'approved', 'rejected')),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 9. Nhật ký sự kiện ẩn danh (NFR07 — không lưu chat, không lưu GPS)
CREATE TABLE IF NOT EXISTS analytics_events (
    id          BIGSERIAL PRIMARY KEY,
    session_id  VARCHAR(64) NOT NULL,
    event_type  VARCHAR(64) NOT NULL CHECK (event_type IN (
        'place_open', 'plan_created', 'plan_revised', 'poi_open',
        'story_open', 'offer_view', 'offer_interest'
    )),
    entity_id   VARCHAR(64),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
