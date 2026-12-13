const API_BASE = "http://127.0.0.1:8000";

async function getCurrentTabUrl() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  return tab?.url || "";
}

function appendMsg(role, text) {
  const chat = document.getElementById("chat");
  const div = document.createElement("div");
  div.className = `msg ${role}`;

  // Escape HTML, turn markdown bullets (- / *) into clean • bullets, strip backticks, and render **bold**
  const formatted = text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/^\s*[-*]\s+/gm, "• ")
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/`([^`]+)`/g, "$1");

  const prefix = role === "user" ? "<strong>You:</strong> " : "<strong>AI:</strong> ";
  div.innerHTML = prefix + formatted;
  chat.appendChild(div);
  chat.scrollTop = chat.scrollHeight;
}

document.getElementById("indexBtn").addEventListener("click", async () => {
  const status = document.getElementById("status");
  const url = await getCurrentTabUrl();
  if (!url.includes("youtube.com/watch") && !url.includes("youtu.be/")) {
    status.textContent = "Please switch to a YouTube video tab first.";
    return;
  }

  status.textContent = "Indexing video transcript...";
  try {
    const res = await fetch(`${API_BASE}/index`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ video_url: url })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Failed to index");
    status.textContent = `Indexed (${data.video_id})! Ask your questions below.`;
  } catch (err) {
    status.textContent = `Error: ${err.message}`;
  }
});

async function sendMessage() {
  const input = document.getElementById("questionInput");
  const question = input.value.trim();
  if (!question) return;

  const url = await getCurrentTabUrl();
  const response_language = document.getElementById("respLang").value;
  input.value = "";
  appendMsg("user", question);

  try {
    const res = await fetch(`${API_BASE}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ video_url: url, question, response_language })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Chat failed");
    appendMsg("bot", data.answer);
  } catch (err) {
    appendMsg("bot", `Error: ${err.message}`);
  }
}

document.getElementById("sendBtn").addEventListener("click", sendMessage);

document.getElementById("questionInput").addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    e.preventDefault();
    sendMessage();
  }
});