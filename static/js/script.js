
const chatForm = document.getElementById("chat-form");

const userInput = document.getElementById("user-input");

const chatArea = document.getElementById("chat-area");

const typingIndicator = document.getElementById("typing-indicator");

const sendButton = document.getElementById("send-button");

const clearButton = document.getElementById("clear-chat");


// Store recent conversation

let conversationHistory = [];

let isThinking = false;


// Initial welcome screen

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


// Remove welcome screen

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


    // Display text safely

    text.textContent = message;

    messageDiv.appendChild(label);

    messageDiv.appendChild(text);

    chatArea.appendChild(messageDiv);

    chatArea.scrollTop = chatArea.scrollHeight;
}


// Show typing animation

function showTyping() {

    typingIndicator.classList.add("active");
}


// Hide typing animation

function hideTyping() {

    typingIndicator.classList.remove("active");
}


// Send message to Flask

async function sendMessage(message) {

    if (isThinking) return;

    isThinking = true;

    sendButton.disabled = true;

    clearButton.disabled = true;

    userInput.disabled = true;


    // Save earlier messages before adding the new one

    const previousHistory = conversationHistory.slice(-12);

    // Add current user message to local history

    conversationHistory.push({
        role: "user",
        content: message
    });


    addMessage(message, "user");

    showTyping();


    try {

        const response = await fetch("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                message: message,

                history: previousHistory

            })

        });


        const data = await response.json();


        if (!response.ok) {

            throw new Error(
                data.error || "Something went wrong."
            );
        }


        // Simulate a short thinking delay

        await new Promise(resolve => setTimeout(resolve, 500));


        hideTyping();

        addMessage(data.response, "bot");


        // Save Hermione's response

        conversationHistory.push({

            role: "assistant",

            content: data.response

        });


        // Keep only recent messages

        conversationHistory = conversationHistory.slice(-12);


    } catch (error) {

        hideTyping();

        const errorMessage =
            "I'm having trouble connecting to the server. Please try again.";

        addMessage(errorMessage, "bot");

        console.error("Chat error:", error);

    } finally {

        isThinking = false;

        sendButton.disabled = false;

        clearButton.disabled = false;

        userInput.disabled = false;

        userInput.focus();
    }
}


// Handle user submission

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

    conversationHistory = [];

    showWelcomeMessage();

    userInput.value = "";

    userInput.focus();
});
