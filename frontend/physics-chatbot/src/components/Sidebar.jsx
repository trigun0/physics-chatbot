import React from "react";

export default function Sidebar({ isOpen, toggleSidebar }) {
  return (
    <aside
      className={`bg-dark text-white p-3 position-fixed h-100 ${
        isOpen ? "translate-x-0" : "translate-x-n100"
      }`}
      style={{
        width: "250px",
        top: "60px", // header height
        left: "0",
        transition: "transform 0.3s ease-in-out",
        transform: isOpen ? "translateX(0)" : "translateX(-100%)",
        zIndex: 1040,
      }}
    >
      <div className="d-flex justify-content-between align-items-center mb-3">
        <h6 className="mb-0">Chat History</h6>
        <button className="btn btn-close btn-close-white" onClick={toggleSidebar}></button>
      </div>

      <ul className="list-unstyled">
        <li className="mb-2">What is Newton’s 2nd law?</li>
        <li className="mb-2">Explain relativity in simple terms</li>
        <li className="mb-2">How does a black hole form?</li>
      </ul>
    </aside>
  );
}
