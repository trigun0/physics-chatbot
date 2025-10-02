import React from "react";

export default function Header({ toggleSidebar, isLoggedIn, onLoginClick, onLogoutClick }) {
  return (
    <header className="bg-dark text-white py-2">
      <div className="container-fluid d-flex justify-content-between align-items-center">
        {/* Mobile sidebar toggle */}
        <button className="btn btn-outline-light d-md-none" onClick={toggleSidebar}>
          ☰
        </button>

        <h5 className="mb-0">Physics AI Chatbot</h5>

        <nav>
          {isLoggedIn ? (
            <button className="btn btn-sm btn-outline-light" onClick={onLogoutClick}>
              Logout
            </button>
          ) : (
            <button className="btn btn-sm btn-light" onClick={onLoginClick}>
              Login
            </button>
          )}
        </nav>
      </div>
    </header>
  );
}
