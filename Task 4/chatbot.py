import nltk
import random
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download tokenizer (run once)
nltk.download('punkt', quiet=True)

# ---------------- CHATBOT DATA ---------------- #
corpus = [
    "Hello, how can I help you?",
    "Hi there!",
    "I am a chatbot designed to assist users.",
    "I can answer general questions.",
    "Python is a popular programming language.",
    "Natural language processing allows computers to understand human language.",
    "You can ask me about Python, AI, or general topics.",
    "Goodbye! Have a great day.",
    "Machine learning is a subset of artificial intelligence.",
    "Chatbots use NLP to communicate with users."
]

# ---------------- TEXT PREPROCESSING ---------------- #
def preprocess(text):
    tokens = nltk.word_tokenize(text.lower())
    return [word for word in tokens if word not in string.punctuation]

# ---------------- RESPONSE FUNCTION ---------------- #
def get_response(user_input):
    corpus.append(user_input)

    vectorizer = TfidfVectorizer(tokenizer=preprocess, stop_words='english')
    tfidf = vectorizer.fit_transform(corpus)

    similarity = cosine_similarity(tfidf[-1], tfidf)
    index = similarity.argsort()[0][-2]

    scores = similarity.flatten()
    scores.sort()

    if scores[-2] == 0:
        response = "I'm sorry, I didn't understand that. Can you rephrase?"
    else:
        response = corpus[index]

    corpus.pop()
    return response

# ---------------- CHAT LOOP ---------------- #
def chatbot():
    print("🤖 Chatbot is online! Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! 👋")
            break

        response = get_response(user_input)
        print("Bot:", response)


# ---------------- RUN BOT ---------------- #
if __name__ == "__main__":
    chatbot()
