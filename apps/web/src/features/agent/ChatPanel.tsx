import { FormEvent, useState } from 'react'
import type { AgentAnswer, PreferenceDepth, PreferenceTopic } from '../../types/contracts'

interface ChatPanelProps {
  topic: PreferenceTopic
  depth: PreferenceDepth
  answer: AgentAnswer | null
  loading: boolean
  error: string | null
  onChangePreference: (topic: PreferenceTopic, depth: PreferenceDepth) => void
  onAsk: (question: string) => void
}

/**
 * Khung hỏi đáp AI có dẫn nguồn & tùy chọn chủ đề/độ sâu (chủ sở hữu: Tú + Hoàng Minh + Cao — A1, A3).
 */
export function ChatPanel({
  topic,
  depth,
  answer,
  loading,
  error,
  onChangePreference,
  onAsk,
}: ChatPanelProps) {
  const [question, setQuestion] = useState('')

  const handleSubmit = (event: FormEvent) => {
    event.preventDefault()
    const trimmed = question.trim()
    if (!trimmed) return
    onAsk(trimmed)
  }

  return (
    <section aria-label="Hỏi đáp hướng dẫn viên AI">
      <div className="row" style={{ marginBottom: 8 }}>
        <select
          className="btn"
          aria-label="Chủ đề quan tâm"
          value={topic}
          onChange={(e) => onChangePreference(e.target.value as PreferenceTopic, depth)}
        >
          <option value="history">Lịch sử</option>
          <option value="architecture">Kiến trúc</option>
        </select>
        <select
          className="btn"
          aria-label="Mức chi tiết"
          value={depth}
          onChange={(e) => onChangePreference(topic, e.target.value as PreferenceDepth)}
        >
          <option value="summary">Tóm tắt</option>
          <option value="detail">Chi tiết</option>
        </select>
      </div>

      <form className="row" onSubmit={handleSubmit}>
        <input
          className="input"
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Hỏi về điểm đang xem..."
        />
        <button type="submit" className="btn btn-primary" disabled={loading}>
          {loading ? 'Đang hỏi...' : 'Hỏi'}
        </button>
      </form>

      {error ? <p className="muted">{error}</p> : null}
      {answer ? (
        <div style={{ marginTop: 8 }}>
          <p style={{ margin: '4px 0' }}>{answer.text}</p>
          <p className="muted" style={{ margin: 0 }}>
            {answer.citations.length === 0
              ? 'Chưa có trích dẫn nguồn duyệt.'
              : `Nguồn: ${answer.citations.map((c) => c.sourceId).join(', ')}`}
          </p>
        </div>
      ) : null}
    </section>
  )
}
