import API_URL from "./config";

export async function register(username, email, password) {
  const res = await fetch(`${API_URL}/register/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, email, password }),
  });
  if (!res.ok) throw new Error("Register failed");
  return res.json();
}

export async function login(username, password) {
  const res = await fetch(`${API_URL}/login/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });
  if (!res.ok) throw new Error("Login failed");
  return res.json(); // { access, refresh }
}

export async function getHistory(token) {
  const res = await fetch(`${API_URL}/history/`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  if (!res.ok) throw new Error("Fetch history failed");
  return res.json();
}

export async function sendMessage(token, text) {
  const res = await fetch(`${API_URL}/message/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ text }),
  });
  if (!res.ok) {
    const textErr = await res.text();
    throw new Error(`Send message failed ${res.status}: ${textErr}`);
  }
  return res.json(); // { user_message, bot_message }
}

export async function logout(token, refresh) {
  const res = await fetch(`${API_URL}/logout/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ refresh }),
  });
  if (!res.ok) throw new Error("Logout failed");
  return res.json();
}
