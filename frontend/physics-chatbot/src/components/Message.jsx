import React from "react";
import "./Message.css";

export default function Message({ sender, text }) {
  return (
    <div className={`message ${sender}`}>
      <div className="message-body">
        <p className="mb-0">{text}</p>
      </div>
    </div>
  );
}
