const API_URL = "http://127.0.0.1:5000/api";

function handleKeyPress(event) {
    if (event.key === "Enter") askQuestion();
}

async function askQuestion() {
    const questionInput = document.getElementById("question");
    const askBtn = document.getElementById("askBtn");
    const welcomeScreen = document.getElementById("welcome-screen");
    const question = questionInput.value.trim();
    if (!question) return;

    askBtn.classList.add('disabled');
    askBtn.textContent = "...";

    if (welcomeScreen) {
        welcomeScreen.style.transition = 'opacity 0.5s var(--animation-easing)';
        welcomeScreen.style.opacity = '0';
        setTimeout(() => welcomeScreen?.remove(), 500);
    }

    addMessage(question, 'user-message');
    questionInput.value = "";

    const loadingId = "loading-" + Date.now();
    addMessage('<div class="skeleton-loading"></div>', 'bot-message', loadingId);

    try {
        const response = await fetch(`${API_URL}/ask`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question })
        });
        const data = await response.json();
        document.getElementById(loadingId)?.remove();

        if (data.success) {
            const formattedAnswer = data.answer.replace(/\n/g, '<br>');
            addMessage(formattedAnswer, 'bot-message');
        } else {
            addMessage("I couldn't find an answer. Try rephrasing.", 'bot-message');
        }
    } catch (error) {
        document.getElementById(loadingId)?.remove();
        addMessage("Server connection error.", 'bot-message');
    } finally {
        askBtn.classList.remove('disabled');
        askBtn.textContent = "GO";
    }
}

function addMessage(content, className, id = null) {
    const chatDisplay = document.getElementById("chat-display");
    const chatContainer = document.getElementById("chat-container");

    const messageDiv = document.createElement("div");
    messageDiv.className = `message ${className}`;
    if (id) messageDiv.id = id;
    messageDiv.innerHTML = content;

    chatDisplay.appendChild(messageDiv);
    chatContainer.scrollTo({ top: chatContainer.scrollHeight, behavior: 'smooth' });
}
function typeWelcomeText() {
    const titleElement = document.getElementById('typing-title');
    const text = "WELCOME TO SUMMIT QUICK ASK";
    let i = 0;
    const speed = 80;

    function type() {
        if (i < text.length) {
            titleElement.textContent += text.charAt(i);
            i++;
            setTimeout(type, speed);
        }
    }

    setTimeout(type, 1800);
}

window.addEventListener('load', typeWelcomeText);