const chatForm = document.getElementById("chat-form");
const chatInput = document.getElementById("chat-input");
const chatMessages = document.getElementById("chat-messages");

function addMessage(text, sender) {
    const messageEl = document.createElement("div");
    messageEl.classList.add("message", sender === "user" ? "message-user" : "message-bot");

    const textEl = document.createElement("p");
    textEl.textContent = text;

    messageEl.appendChild(textEl);
    chatMessages.appendChild(messageEl);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function sendMessage(message) {
    const response = await fetch("/api/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            message: message,
            language: "en",
        }),
    });

    if (!response.ok) {
        throw new Error("Request failed with status " + response.status);
    }

    const data = await response.json();
    return data.reply;
}

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = chatInput.value.trim();
    if (!message) {
        return;
    }

    addMessage(message, "user");
    chatInput.value = "";
    chatInput.disabled = true;

    try {
        const reply = await sendMessage(message);
        addMessage(reply, "bot");
    } catch (error) {
        addMessage("Sorry, something went wrong. Please try again.", "bot");
        console.error("Chat error:", error);
    } finally {
        chatInput.disabled = false;
        chatInput.focus();
    }
});