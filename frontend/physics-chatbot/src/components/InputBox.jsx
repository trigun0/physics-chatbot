import React, { useState } from "react";

export default function InputBox({ onSend }) {
  const [value, setValue] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!value.trim()) return;
    onSend(value);
    setValue("");
  };

  return (
    <form className="d-flex border-top p-2" onSubmit={handleSubmit}>
      <input
        type="text"
        className="form-control me-2"
        placeholder="Type your physics question..."
        value={value}
        onChange={(e) => setValue(e.target.value)}
      />
      <button type="submit" className="btn btn-dark">Send</button>
    </form>
  );
}
