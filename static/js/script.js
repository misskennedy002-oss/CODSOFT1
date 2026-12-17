
const chatForm = document.getElementById("chat-form");

const userInput = document.getElementById("user-input");

const chatArea = document.getElementById("chat-area");

const typingIndicator = document.getElementById("typing-indicator");

const sendButton = document.getElementById("send-button");

const clearButton = document.getElementById("clear-chat");

let isThinking = false;


// Initial welcome message

function showWelcomeMessage() {

    chatArea.innerHTML = `
        <div class="welcome-message">
            <div class="welcome-icon">✧</div>

            <h2>Welcome to my world!</h2>

            <p>
                I'm Hermione Granger.
                What would you like to know?
            </p>

            <span>Knowledge is always worth pursuing.</span>
        </div>
    `;
}


// Remove welcome screen when conversation begins

function removeWelcomeMessage() {

    const welcome = chatArea.querySelector(".welcome-message");

    if (welcome) {
        welcome.remove();
    }
}


// Display messages

function addMessage(message, sender) {

    removeWelcomeMessage();

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message");

    const label = document.createElement("span");

    label.classList.add("message-label");

    const text = document.createElement("p");

    if (sender === "user") {

        messageDiv.classList.add("user-message");

        label.textContent = "YOU";

    } else {

        messageDiv.classList.add("bot-message");

        label.textContent = "HERMIONE";
    }

    // textContent prevents user input from being treated as HTML

    text.textContent = message;

    messageDiv.appendChild(label);

    messageDiv.appendChild(text);

    chatArea.appendChild(messageDiv);

    chatArea.scrollTop = chatArea.scrollHeight;
}


// Show thinking animation

function showTyping() {

    typingIndicator.classList.add("active");

    chatArea.scrollTop = chatArea.scrollHeight;
}


// Hide thinking animation

function hideTyping() {

    typingIndicator.classList.remove("active");
}


// Send message to backend

async function sendMessage(message) {

    if (isThinking) return;

    isThinking = true;

    sendButton.disabled = true;

    clearButton.disabled = true;

    userInput.disabled = true;

    addMessage(message, "user");

    showTyping();

    try {

        const response = await fetch("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });


        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        // Small delay for the thinking effect

        await new Promise(resolve => setTimeout(resolve, 450));

        hideTyping();

        addMessage(data.response, "bot");


    } catch (error) {

        hideTyping();

        addMessage(
            "I'm having trouble connecting to the server. Please try again.",
            "bot"
        );

        console.error("Chat error:", error);

    } finally {

        isThinking = false;

        sendButton.disabled = false;

        clearButton.disabled = false;

        userInput.disabled = false;

        userInput.focus();
    }
}


// Handle form submission

chatForm.addEventListener("submit", function(event) {

    event.preventDefault();

    const message = userInput.value.trim();

    if (!message || isThinking) return;

    userInput.value = "";

    sendMessage(message);
});


// Clear conversation

clearButton.addEventListener("click", function() {

    if (isThinking) return;

    showWelcomeMessage();

    userInput.value = "";

    userInput.focus();
});
