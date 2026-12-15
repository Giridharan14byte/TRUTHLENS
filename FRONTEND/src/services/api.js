const API_URL = "http://127.0.0.1:8000";

export async function analyzeClaim(text) {
  const res = await fetch(`${API_URL}/analyze`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text, user_id: "demo" }),
  });

  return res.json();
}

export async function getHistory() {
  const res = await fetch(`${API_URL}/history/{demo}`);
  return res.json();
}