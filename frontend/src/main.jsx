import React, { useEffect, useMemo, useRef, useState } from "react";
import { createRoot } from "react-dom/client";
import { Bot, Database, Loader2, Send, UserRound } from "lucide-react";
import "./styles.css";

const API_URL = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

function App() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content: "Hi. Ask your LangGraph assistant anything.",
    },
  ]);
  const [input, setInput] = useState("");
  const [isSending, setIsSending] = useState(false);
  const [error, setError] = useState("");
  const [threadId] = useState(() => {
    const saved = localStorage.getItem("threadId");

    if (saved) {
      return saved;
    }

    const next = `web-${crypto.randomUUID()}`;
    localStorage.setItem("threadId", next);
    return next;
  });
  const endRef = useRef(null);

  const canSend = useMemo(() => input.trim().length > 0 && !isSending, [input, isSending]);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isSending]);

  async function sendMessage(event) {
    event.preventDefault();

    const message = input.trim();

    if (!message) {
      return;
    }

    setInput("");
    setError("");
    setIsSending(true);
    setMessages((current) => [...current, { role: "user", content: message }]);

    try {
      const response = await fetch(`${API_URL}/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message,
          thread_id: threadId,
        }),
      });

      if (!response.ok) {
        const details = await response.json().catch(() => ({}));
        throw new Error(details.detail ?? "The API request failed.");
      }

      const data = await response.json();
      setMessages((current) => [
        ...current,
        {
          role: "assistant",
          content: data.answer,
        },
      ]);
    } catch (err) {
      setError(err.message);
    } finally {
      setIsSending(false);
    }
  }

  return (
    <main className="app-shell">
      <aside className="sidebar">
        <div>
          <div className="brand-mark">
            <Bot size={24} />
          </div>
          <h1>LangGraph Chat</h1>
          <p>React frontend, FastAPI backend, and MySQL chat history.</p>
        </div>

        <div className="status-panel">
          <Database size={18} />
          <span>Thread</span>
          <strong>{threadId}</strong>
        </div>
      </aside>

      <section className="chat-panel" aria-label="Chat">
        <div className="messages">
          {messages.map((message, index) => (
            <article className={`message ${message.role}`} key={`${message.role}-${index}`}>
              <div className="avatar" aria-hidden="true">
                {message.role === "assistant" ? <Bot size={18} /> : <UserRound size={18} />}
              </div>
              <p>{message.content}</p>
            </article>
          ))}

          {isSending && (
            <article className="message assistant">
              <div className="avatar" aria-hidden="true">
                <Loader2 className="spin" size={18} />
              </div>
              <p>Thinking...</p>
            </article>
          )}

          <div ref={endRef} />
        </div>

        {error && <div className="error">{error}</div>}

        <form className="composer" onSubmit={sendMessage}>
          <textarea
            aria-label="Message"
            placeholder="Type a message..."
            value={input}
            onChange={(event) => setInput(event.target.value)}
            onKeyDown={(event) => {
              if (event.key === "Enter" && !event.shiftKey) {
                event.preventDefault();
                sendMessage(event);
              }
            }}
          />
          <button type="submit" disabled={!canSend} aria-label="Send message">
            {isSending ? <Loader2 className="spin" size={20} /> : <Send size={20} />}
          </button>
        </form>
      </section>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);
