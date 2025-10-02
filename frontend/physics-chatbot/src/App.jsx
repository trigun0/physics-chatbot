import React, { useState, useEffect } from "react";
import ChatWindow from "./components/ChatWindow";
import LoginModal from "./components/LoginModal";
import { login, register, getHistory, sendMessage, logout } from "./api";

export default function App() {
  const [messages, setMessages] = useState([]);
  const [showLogin, setShowLogin] = useState(false);
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  useEffect(() => {
    const token = localStorage.getItem("access");
    if (token) {
      setIsAuthenticated(true);
      loadHistory(token);
    }
  }, []);

  async function loadHistory(token) {
    try {
      const history = await getHistory(token);
      setMessages(history);
    } catch (err) {
      console.error("Failed to load history", err);
    }
  }

  async function handleLogin(username, password) {
    try {
      const data = await login(username, password);
      localStorage.setItem("access", data.access);
      localStorage.setItem("refresh", data.refresh);
      setIsAuthenticated(true);
      setShowLogin(false);
      await loadHistory(data.access);
    } catch (err) {
      console.error(err);
      alert("Login failed. Check credentials.");
    }
  }

  async function handleRegister(username, email, password) {
    try {
      await register(username, email, password);
      await handleLogin(username, password);
    } catch (err) {
      console.error(err);
      alert("Registration failed. Username or email may already exist.");
    }
  }

  async function handleLogout() {
    try {
      const token = localStorage.getItem("access");
      const refresh = localStorage.getItem("refresh");
      await logout(token, refresh);
    } catch (err) {
      console.error("Logout error:", err);
    } finally {
      localStorage.removeItem("access");
      localStorage.removeItem("refresh");
      setIsAuthenticated(false);
      setMessages([]);
    }
  }

  // Optimistic UI: append user message locally, then get bot answer
  async function handleSend(text) {
    if (!isAuthenticated) {
      alert("Please login to chat.");
      return;
    }

    const timestamp = new Date().toISOString();
    const localUserMessage = {
      id: `local-${Date.now()}`,
      user: null,
      sender: "user",
      text,
      timestamp,
    };

    // show user message immediately
    setMessages((prev) => [...prev, localUserMessage]);

    try {
      const token = localStorage.getItem("access");
      const data = await sendMessage(token, text);
      // data.bot_message contains saved bot message
      setMessages((prev) => [...prev, data.bot_message]);
    } catch (err) {
      console.error("Send message error:", err);
      setMessages((prev) => [
        ...prev,
        { id: `err-${Date.now()}`, sender: "bot", text: "Error: could not get answer." },
      ]);
    }
  }

  return (
    <div>
      <header className="d-flex justify-content-between align-items-center p-2 bg-dark text-white">
        <h4 style={{ marginLeft: "8px" }}>Physics AI Chatbot (Stored Answers)</h4>
        {isAuthenticated ? (
          <button className="btn btn-sm btn-outline-light me-2" onClick={handleLogout}>
            Logout
          </button>
        ) : (
          <button className="btn btn-sm btn-light me-2" onClick={() => setShowLogin(true)}>
            Login / Register
          </button>
        )}
      </header>

      <ChatWindow messages={messages} onSend={handleSend} isAuthenticated={isAuthenticated} />

      <LoginModal
        show={showLogin}
        handleClose={() => setShowLogin(false)}
        handleLogin={handleLogin}
        handleRegister={handleRegister}
      />
    </div>
  );
}
