const form = document.getElementById("chat-form");
const input = document.getElementById("query");
const log = document.getElementById("log");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const query = input.value.trim();
  if (!query) return;

  const userLine = document.createElement("div");
  userLine.className = "msg-user";
  userLine.textContent = `You: ${query}`;
  log.appendChild(userLine);

  const answerLine = document.createElement("div");
  answerLine.className = "msg-answer";
  log.appendChild(answerLine);

  input.value = "";
  input.disabled = true;

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query }),
    });

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      answerLine.textContent += decoder.decode(value, { stream: true });
      log.scrollTop = log.scrollHeight;
    }
  } catch (err) {
    answerLine.textContent = `Error: ${err}`;
  } finally {
    input.disabled = false;
    input.focus();
  }
});
