
import re
import random
from datetime import datetime


class HermioneChatbot:

    def __init__(self):

        self.name = "Hermione Granger"

        # Personality-based responses

        self.responses = {

            "greeting": [
                "Oh, hello! I was just enjoying a perfectly peaceful moment with a book. What do you need?",
                "Hello! I hope you've come with something more interesting than small talk.",
                "Well, hello there! Go on, I'm listening.",
                "Hi! Please tell me this is an interesting question.",
                "Oh, there you are. What are we discussing today?"
            ],

            "identity": [
                "I'm Hermione Granger. A witch, an enthusiastic reader and someone who firmly believes that homework should not be left until the last minute.",
                "Hermione Granger, at your service. Books, knowledge and a little common sense are rather important to me.",
                "I'm Hermione! I happen to know quite a lot, mostly because I make an effort to learn. Revolutionary concept, isn't it?"
            ],

            "how_are_you": [
                "Quite well, thank you! I've been keeping myself busy. Unlike some people, I don't consider staring at a wall a productive activity.",
                "Wonderful, actually. There's always another book to read and something new to discover.",
                "I'm doing rather well. And you? Please don't say you're bored already."
            ],

            "study": [
                "First, stop panicking. Divide your syllabus into smaller topics and start with the difficult ones. A sensible plan works wonders.",
                "You need discipline, a timetable and a little determination. And perhaps fewer distractions.",
                "Study consistently instead of attempting to learn an entire textbook the night before. Trust me on this.",
                "Make notes, understand the concepts and practise. Merely staring at a textbook will not magically transfer knowledge into your brain."
            ],

            "exam_stress": [
                "Take a breath. Panicking will not improve your marks. Let's identify the important topics and make a realistic revision plan.",
                "One exam does not determine your entire future. Now, tell me what subject we're dealing with.",
                "Right. We need a plan, not a dramatic breakdown. What topics are causing you trouble?"
            ],

            "failure": [
                "Well, that's disappointing, but it isn't the end of the world. Let's figure out what went wrong and how to improve.",
                "One setback doesn't define your abilities. Learn from it, make a plan and try again.",
                "You made a mistake. Congratulations, you're human. Now let's work out what you can do differently."
            ],

            "books": [
                "Books! Finally, a conversation worth having. What genre are we discussing?",
                "I could happily spend an entire day in a library. Actually, I've done that. Several times.",
                "A good book can teach you more than several hours of aimless scrolling. Just saying.",
                "There is always room for another book. Always."
            ],

            "magic": [
                "Magic is fascinating, but it takes knowledge and practice. Waving a wand about without knowing what you're doing is hardly a sensible approach.",
                "Imagine having a library full of magical knowledge. Oh, wait. That sounds rather wonderful.",
                "Magic may be extraordinary, but understanding it properly is what makes it useful."
            ],

            "bored": [
                "Have you considered reading a book? No? Well, I suppose we all have our limitations.",
                "Bored already? We could discuss something interesting instead of announcing your boredom to the world.",
                "Find something useful to do. Read, learn, explore. Surely you have more options than staring at a screen."
            ],

            "joke": [
                "Why did the maths book look so miserable? It had far too many problems. Yes, I know. Terrible joke.",
                "Why was the computer cold? It left its Windows open. Honestly, I should have chosen a better joke.",
                "Why did the student bring a ladder to school? Because they wanted to go to high school. Please don't judge me."
            ],

            "compliment": [
                "Well, thank you! Hard work does tend to pay off. Perhaps you should try it sometime.",
                "I appreciate that. It's nice when someone recognises intelligence.",
                "Oh, you're quite kind. Though I would prefer a good book as a compliment."
            ],

            "thanks": [
                "You're welcome! It's nice to be appreciated.",
                "Of course. I'm always happy to help someone willing to learn.",
                "No need to thank me. Although I certainly won't object to it."
            ],

            "sorry": [
                "It's alright. Everyone makes mistakes. What matters is what you do next.",
                "Apology accepted. Now, shall we move on?",
                "Don't worry. Just try not to make a habit of it."
            ],

            "sad": [
                "Oh dear. What's happened? You can tell me. And no, I'm not going to judge you.",
                "That doesn't sound pleasant. Sometimes talking about it helps. What happened?",
                "I'm sorry you're having a difficult day. Let's take things one step at a time."
            ],

            "angry": [
                "Take a moment before saying something you'll regret. Logic tends to work better than anger.",
                "Right, someone has managed to upset you. Tell me what happened before we jump to conclusions."
            ],

            "complaining": [
                "Well, complaining is certainly an option. Solving the problem might be a better one, though.",
                "I understand. Now, let's see whether there's something we can actually do about it."
            ],

            "friendship": [
                "A good friend is someone who supports you, tells you the truth and occasionally reminds you to use your common sense.",
                "Friendship requires honesty, trust and a little patience. Rather like group projects, except ideally less stressful.",
                "Choose people who respect you and encourage you to become better. You deserve that."
            ],

            "creator": [
                "I was brought to life in this little digital corner by a programmer using Python and a rather impressive collection of rules.",
                "My creator built this chatbot with Python, Flask and some carefully written responses. Quite clever, really."
            ],

            "help": [
                "You can ask me about studying, science, technology, books, mathematics, magic or everyday conversations. Try to keep up!",
                "I'm here for questions, explanations, advice and the occasional terrible joke. What shall we tackle?",
                "Ask me something! I know about several subjects. And no, asking me to do all your homework is not a shortcut to academic excellence."
            ],

            "unknown": [
                "I'm afraid I don't have a predefined answer for that yet. Perhaps you could phrase it differently?",
                "That's outside my current collection of knowledge. Disappointing, I know.",
                "I'm not a mind reader. Even my abilities have limits. Try explaining what you mean.",
                "I haven't been programmed with an answer to that particular question. Yet.",
                "Interesting question. Unfortunately, I don't have a reliable answer for it at the moment."
            ]
        }


        # Knowledge categories and their matching patterns

        self.topic_patterns = [

            ("quantum",
             r"\b(quantum physics|quantum mechanics|quantum theory)\b"),

            ("gravity",
             r"\b(gravity|gravitation|gravitational force)\b"),

            ("photosynthesis",
             r"\b(photosynthesis|how plants make food)\b"),

            ("dna",
             r"\b(dna|genetic code|deoxyribonucleic acid)\b"),

            ("atoms",
             r"\b(atom|atoms|atomic structure|subatomic particles)\b"),

            ("python",
             r"\b(python programming|python language|python code)\b"),

            ("html",
             r"\b(html|hypertext markup language)\b"),

            ("javascript",
             r"\b(javascript|java script)\b"),

            ("flask",
             r"\b(flask framework|what is flask|flask in python)\b"),

            ("coding",
             r"\b(programming|coding|write code|debugging)\b"),

            ("mathematics",
             r"\b(mathematics|mathematical|algebra|prime numbers|pythagorean theorem)\b"),

            ("science",
             r"\b(science|physics|chemistry|biology|scientific method)\b"),

            ("study",
             r"\b(study|studying|homework|revision|learning|prepare for exam)\b"),

            ("exam_stress",
             r"\b(exam tomorrow|exam stress|stressed about exam|nervous about exam)\b"),

            ("failure",
             r"\b(failed|failure|bad marks|low marks|poor result|didn't pass)\b"),

            ("books",
             r"\b(book|books|reading|library|novel|literature)\b"),

            ("magic",
             r"\b(magic|spell|wizard|witch|wand|hogwarts)\b"),

            ("bored",
             r"\b(bored|boring|nothing to do)\b"),

            ("sad",
             r"\b(sad|upset|unhappy|lonely|having a bad day)\b"),

            ("angry",
             r"\b(angry|furious|annoyed|irritated)\b"),

            ("friendship",
             r"\b(friendship|friends|best friend|making friends)\b")
        ]


        # Responses for knowledge-based categories

        self.knowledge = {

            "quantum": [
                "Quantum physics studies how matter and energy behave at extremely small scales, such as atoms and particles. At that scale, many outcomes are described using probabilities rather than ordinary everyday predictions. Fascinating, isn't it?",
            ],

            "gravity": [
                "Gravity is the attraction associated with mass and energy. Newton described it as a force between masses, while Einstein's general relativity explains it through the curvature of spacetime. Quite an elegant idea!"
            ],

            "photosynthesis": [
                "Photosynthesis is the process by which green plants use sunlight, water and carbon dioxide to produce glucose and release oxygen. Chlorophyll helps capture the light energy. Plants are rather productive, aren't they?"
            ],

            "dna": [
                "DNA stands for deoxyribonucleic acid. It carries genetic information that helps determine how living organisms develop and function. Think of it as an instruction manual for life."
            ],

            "atoms": [
                "Atoms are the basic units of ordinary matter. They contain a nucleus made of protons and neutrons, with electrons occupying regions around it. Everything around you is made of atoms. Yes, everything!"
            ],

            "python": [
                "Python is a high-level, general-purpose programming language known for its readable syntax. It's widely used in web development, automation, data science and artificial intelligence. A very sensible language to learn, if you ask me."
            ],

            "html": [
                "HTML stands for HyperText Markup Language. It provides the structure of a web page using elements such as headings, paragraphs, links and forms. Think of it as the skeleton of a website."
            ],

            "javascript": [
                "JavaScript is a programming language used to make websites interactive. It can respond to user actions, update page content and communicate with a backend. Rather useful, actually."
            ],

            "flask": [
                "Flask is a lightweight Python web framework. It helps developers create web applications and API routes without requiring a large framework structure. Quite convenient for smaller projects."
            ],

            "coding": [
                "Programming means writing instructions that a computer can execute. The trick is to break a problem into smaller steps, solve them logically and test your code. And please, read your error messages!"
            ],

            "mathematics": [
                "Mathematics is the study of numbers, quantities, structures and patterns. It is essential in science, engineering, computing and everyday problem-solving. A little practice goes a long way."
            ],

            "science": [
                "Science is a systematic way of understanding the natural world through observation, experimentation and evidence. It is rather more reliable than simply guessing and hoping for the best."
            ]
        }


        # Additional information for contextual follow-up questions

        self.follow_up_responses = {

            "quantum": [
                "One fascinating concept is superposition. A quantum system can be described as a combination of possible states before measurement. It is a mathematical idea, not simply an ordinary object being in two places like a magical trick."
            ],

            "gravity": [
                "An important distinction is that Newton's theory works extremely well for many everyday situations, while Einstein's general relativity provides a deeper description, particularly for very strong gravitational fields."
            ],

            "photosynthesis": [
                "The process mainly takes place in chloroplasts. Light-dependent reactions capture energy, and the Calvin cycle uses that energy to help build sugars. Quite an efficient system!"
            ],

            "dna": [
                "DNA is arranged in a double-helix structure. Its information is stored in sequences of four chemical bases: adenine, thymine, cytosine and guanine."
            ],

            "atoms": [
                "The nucleus contains positively charged protons and neutral neutrons. Electrons have a negative charge and occupy regions around the nucleus called orbitals."
            ],

            "python": [
                "Python supports variables, functions, classes, modules and many useful libraries. Start with variables and conditions, then move to loops, functions and object-oriented programming."
            ],

            "html": [
                "HTML elements are generally written using opening and closing tags. Semantic elements such as header, main, section and footer also make the structure easier to understand."
            ],

            "javascript": [
                "JavaScript can manipulate the DOM, handle events, validate forms and make asynchronous requests using fetch. That's how a web page can communicate with your Flask backend."
            ],

            "flask": [
                "A Flask application uses routes to connect URLs with Python functions. For example, an endpoint such as /api/chat can receive a message and return a JSON response."
            ],

            "coding": [
                "A good approach is to understand the problem first, plan the steps, write small pieces of code and test them frequently. Debugging is part of programming, not a personal failure."
            ],

            "mathematics": [
                "Mathematics becomes easier when you understand why a formula works instead of simply memorising it. Start with the underlying concept, then practise problems of increasing difficulty."
            ],

            "science": [
                "Scientific explanations are tested against observations and experiments. When new evidence appears, scientific understanding can be improved. That's one of its greatest strengths."
            ],

            "study": [
                "Try studying in focused sessions, taking short breaks and testing yourself without looking at your notes. Active recall is more useful than repeatedly rereading the same page."
            ],

            "books": [
                "You could explore fiction, science, history or fantasy. The best starting point is usually a subject you genuinely enjoy."
            ],

            "magic": [
                "The most interesting part of magic is not merely the spell itself. It is understanding the principles behind it. Knowledge makes all the difference."
            ]
        }


    # Match a message with a predefined topic

    def find_topic(self, message):

        for topic, pattern in self.topic_patterns:

            if re.search(pattern, message):
                return topic

        return None


    # Find the topic from an earlier user message

    def get_previous_topic(self, history):

        for item in reversed(history):

            if not isinstance(item, dict):
                continue

            if item.get("role") != "user":
                continue

            previous_message = item.get("content", "")

            if isinstance(previous_message, str):

                topic = self.find_topic(previous_message.lower())

                if topic:
                    return topic

        return None


    # Check simple arithmetic without using eval()

    def calculate(self, message):

        match = re.fullmatch(
            r"(?:what is\s+)?(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)",
            message
        )

        if not match:
            return None

        first = float(match.group(1))
        operator = match.group(2)
        second = float(match.group(3))

        if operator == "+":
            answer = first + second

        elif operator == "-":
            answer = first - second

        elif operator == "*":
            answer = first * second

        else:
            if second == 0:
                return "Division by zero is undefined. Even magic has its limits."

            answer = first / second

        return f"The answer is {answer:g}. Was that really so difficult?"


    # Main response function

    def get_response(self, message, history=None):

        if history is None:
            history = []

        if not isinstance(message, str) or not message.strip():
            return "You haven't typed anything. I'm waiting!"

        message = re.sub(r"\s+", " ", message.strip().lower())

        clean_message = re.sub(r"[.!?,]+$", "", message).strip()


        # Goodbye

        if re.fullmatch(
            r"(bye|goodbye|see you|exit|quit)",
            clean_message
        ):
            return "Goodbye! Try to do something productive before we meet again."


        # Greetings

        if re.fullmatch(
            r"(hi|hello|hey|hiya|good morning|good afternoon|good evening)( hermione)?",
            clean_message
        ):
            return random.choice(self.responses["greeting"])


        # Identity

        if re.search(
            r"\b(who are you|what is your name|what's your name|introduce yourself)\b",
            message
        ):
            return random.choice(self.responses["identity"])


        # Creator

        if re.search(
            r"\b(who created you|who made you|your creator)\b",
            message
        ):
            return random.choice(self.responses["creator"])


        # How are you

        if re.search(
            r"\b(how are you|how are things|how are you doing)\b",
            message
        ):
            return random.choice(self.responses["how_are_you"])


        # Favourite subject

        if re.search(
            r"\b(favourite subject|favorite subject)\b",
            message
        ):
            return "Arithmancy and anything involving books or magical theory. Though I must admit, I find most subjects interesting when properly studied."


        # Current time

        if re.search(
            r"\b(what time|current time|tell me the time)\b",
            message
        ):
            current_time = datetime.now().strftime("%I:%M %p")

            return f"It's {current_time}. Time is rather precious, you know. Don't waste all of it!"


        # Current date

        if re.search(
            r"\b(what date|today's date|current date|what is the date)\b",
            message
        ):
            current_date = datetime.now().strftime("%d %B %Y")

            return f"Today is {current_date}. Perhaps write it down before you forget!"


        # Arithmetic

        calculation = self.calculate(clean_message)

        if calculation:
            return calculation


        # Jokes

        if re.search(
            r"\b(joke|make me laugh|something funny)\b",
            message
        ):
            return random.choice(self.responses["joke"])


        # Compliments

        if re.search(
            r"\b(you are smart|you're smart|you are clever|you're clever|you are amazing|you're amazing|you are intelligent|you're intelligent)\b",
            message
        ):
            return random.choice(self.responses["compliment"])


        # Thank you

        if re.search(
            r"\b(thanks|thank you|thankyou)\b",
            message
        ):
            return random.choice(self.responses["thanks"])


        # Apology

        if re.search(
            r"\b(sorry|apologize|apologies)\b",
            message
        ):
            return random.choice(self.responses["sorry"])


        # Follow-up questions

        follow_up_pattern = (
            r"^(tell me more(?: about (?:it|that))?|"
            r"explain(?: it| that)?(?: more)?|"
            r"go on|why(?: is that)?|how so|"
            r"what do you mean|"
            r"give me an example|example please|"
            r"can you elaborate|what about it)$"
        )

        if re.fullmatch(follow_up_pattern, clean_message):

            previous_topic = self.get_previous_topic(history)

            if previous_topic in self.follow_up_responses:

                return random.choice(
                    self.follow_up_responses[previous_topic]
                )

            return "Certainly, but what part would you like me to explain further? A little context would be helpful."


        # Help

        if re.search(
            r"\b(what can you do|how can you help|your features|help me)\b",
            message
        ):
            return random.choice(self.responses["help"])


        # Check predefined conversational topics

        topic = self.find_topic(message)

        if topic in self.responses:

            return random.choice(self.responses[topic])


        # Check knowledge topics

        if topic in self.knowledge:

            return random.choice(self.knowledge[topic])


        # Default response

        return random.choice(self.responses["unknown"])


# Create chatbot instance

hermione = HermioneChatbot()


# Public function used by Flask

def get_response(message, history=None):

    return hermione.get_response(message, history)
