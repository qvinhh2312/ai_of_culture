FROM postgis/postgis:16-3.4

# Cài thêm tiện ích mở rộng pgvector trên nền PostgreSQL 16 + PostGIS 3.4
RUN apt-get update \
    && apt-get install -y --no-install-recommends postgresql-16-pgvector \
    && rm -rf /var/lib/apt/lists/*
