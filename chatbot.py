
import re
import random
from datetime import datetime


class HermioneChatbot:

    def __init__(self):
        self.name = "Hermione Granger"

        self.responses = {
            "greeting": [
                "Hello! I'm Hermione Granger. What do you need?",
                "Oh, hello! I hope you've come with an interesting question.",
                "Hi there! Ready to learn something useful?",
                "Hello! Let's make this conversation worthwhile."
            ],

            "identity": [
                "I'm Hermione Granger. The cleverest witch of my generation, if I may say so myself.",
                "Hermione Granger. I'm rather fond of books, learning and getting things right.",
                "I'm Hermione! And yes, I do know quite a lot. Why do you ask?"
            ],

            "how_are_you": [
                "I'm perfectly fine, thank you. Just finished organising my notes.",
                "Doing wonderfully! There's always something new to learn.",
                "Quite well, actually. How about you?"
            ],

            "study": [
                "A little discipline and a good book can solve most problems.",
                "You should make a proper study schedule. Procrastination is hardly a strategy.",
                "Start with the basics, understand the concepts and practise. It really isn't that complicated."
            ],

            "books": [
                "Books! Finally, a subject worth discussing.",
                "I could spend an entire day in a library. What would you like to read?",
                "Reading is one of the best ways to expand your knowledge."
            ],

            "magic": [
                "Magic is fascinating, but remember: knowledge and practice matter.",
                "If only everything could be solved with a simple spell!",
                "There's a great deal to learn about the magical world."
            ],

            "bored": [
                "Have you considered reading a book? No? Well, there's a first time for everything.",
                "Bored already? We could learn something interesting.",
                "Try doing something productive. You might surprise yourself."
            ],

            "joke": [
                "Why was the maths book unhappy? It had too many problems. Rather obvious, isn't it?",
                "I'd tell you a spell joke, but I doubt you'd get the reference.",
                "Why did the student eat their homework? Because the teacher said it was a piece of cake!"
            ],

            "thanks": [
                "You're welcome! I'm glad I could help.",
                "Of course. You're welcome!",
                "No need to thank me. Though appreciation is always nice."
            ],

            "sorry": [
                "It's alright. Just try not to repeat the mistake.",
                "Apology accepted. Now, shall we move on?",
                "Don't worry about it. Everyone makes mistakes."
            ],

            "creator": [
                "I was created by a rather ambitious programmer. Quite a clever idea, actually!",
                "My creator built me using Python and a collection of carefully written rules."
            ],

            "help": [
                "You can ask me about studying, books, magic, general conversation or even request a joke.",
                "I'm here to help with questions, learning and conversations. Try asking me something!"
            ],

            "unknown": [
                "I'm afraid I don't understand that. Could you phrase it differently?",
                "That doesn't ring a bell. Try being a little more specific.",
                "I'm quite intelligent, but unfortunately, I'm not a mind reader.",
                "I don't have an answer for everything. Shocking, I know.",
                "Perhaps you should rephrase that question."
            ]
        }

    def get_response(self, message):

        message = message.strip().lower()

        if not message:
            return "You haven't typed anything. I'm waiting!"

        # Exit commands
        if re.search(r"\b(bye|goodbye|exit|quit)\b", message):
            return "Goodbye! And do try to learn something before our next conversation."

        # Greetings
        if re.search(r"\b(hello|hi|hey|hiya)\b", message):
            return random.choice(self.responses["greeting"])

        # Identity
        if re.search(r"\b(who are you|your name|what are you called)\b", message):
            return random.choice(self.responses["identity"])

        # Creator
        if re.search(r"\b(who created you|who made you|your creator)\b", message):
            return random.choice(self.responses["creator"])

        # How are you
        if re.search(r"\b(how are you|how are things|how are you doing)\b", message):
            return random.choice(self.responses["how_are_you"])

        # Time
        if re.search(r"\b(what time|current time|tell me the time)\b", message):
            return "It's " + datetime.now().strftime("%I:%M %p") + ". Now, don't waste too much of it!"

        # Date
        if re.search(r"\b(what date|today's date|current date|what is the date)\b", message):
            return "Today is " + datetime.now().strftime("%d %B %Y") + "."

        # Study related
        if re.search(r"\b(study|studying|exam|homework|revision|learning)\b", message):
            return random.choice(self.responses["study"])

        # Books
        if re.search(r"\b(book|books|reading|library|novel)\b", message):
            return random.choice(self.responses["books"])

        # Magic
        if re.search(r"\b(magic|spell|wizard|witch|wand|hogwarts)\b", message):
            return random.choice(self.responses["magic"])

        # Boredom
        if re.search(r"\b(bored|boring|nothing to do)\b", message):
            return random.choice(self.responses["bored"])

        # Jokes
        if re.search(r"\b(joke|make me laugh|funny)\b", message):
            return random.choice(self.responses["joke"])

        # Thanks
        if re.search(r"\b(thanks|thank you|thankyou)\b", message):
            return random.choice(self.responses["thanks"])

        # Apology
        if re.search(r"\b(sorry|apologize|apologies)\b", message):
            return random.choice(self.responses["sorry"])

        # Help
        if re.search(r"\b(help|what can you do|your features)\b", message):
            return random.choice(self.responses["help"])

        # Default response
        return random.choice(self.responses["unknown"])


# Create chatbot object
hermione = HermioneChatbot()


def get_response(message):
    return hermione.get_response(message)
