import React, { useState, useRef, useEffect } from "react";

export default function ChatWindow({ messages, onSend, isAuthenticated }) {
  const [input, setInput] = useState("");
  const boxRef = useRef(null);

  useEffect(() => {
    // scroll to bottom whenever messages change
    if (boxRef.current) {
      boxRef.current.scrollTop = boxRef.current.scrollHeight;
    }
  }, [messages]);

  function handleSendClick() {
    if (!isAuthenticated) {
      alert("Please log in to chat!");
      return;
    }
    if (input.trim()) {
      onSend(input.trim());
      setInput("");
    }
  }

  function onKeyDown(e) {
    if (e.key === "Enter") {
      handleSendClick();
    }
  }

  return (
    <div className="container mt-3">
      <div
        ref={boxRef}
        className="chat-box border rounded p-3 mb-3"
        style={{ height: "70vh", overflowY: "auto" }}
      >
        {messages.map((msg, idx) => (
          <div
            key={msg.id || idx}
            className={msg.sender === "user" ? "text-end mb-2" : "text-start mb-2"}
          >
            <span className={`badge ${msg.sender === "user" ? "bg-primary" : "bg-secondary"}`}>
              {msg.sender}: {msg.text}
            </span>
          </div>
        ))}
      </div>

      <div className="d-flex">
        <input
          type="text"
          className="form-control"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={onKeyDown}
          placeholder={isAuthenticated ? "Type your question..." : "Login to chat"}
          disabled={!isAuthenticated}
        />
        <button className="btn btn-success ms-2" onClick={handleSendClick}>
          Send
        </button>
      </div>
    </div>
  );
}
