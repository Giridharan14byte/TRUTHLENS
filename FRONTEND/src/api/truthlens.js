const API = "http://127.0.0.1:8000";

export async function verifyClaim(text) {
  const res = await fetch(`${API}/analyze`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      input_text: text
    })
  });

  if (!res.ok) {
    throw new Error("Backend error");
  }

  return await res.json();
}
