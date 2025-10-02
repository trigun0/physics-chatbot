import React from "react";
import { Toast, ToastContainer } from "react-bootstrap";

export default function LoginToast({ show }) {
  return (
    <ToastContainer position="top-center" className="p-3">
      <Toast bg="warning" show={show}>
        <Toast.Body>Please log in to chat with the AI chatbot.</Toast.Body>
      </Toast>
    </ToastContainer>
  );
}
