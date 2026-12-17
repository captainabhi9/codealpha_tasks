import json
import random
import re

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# 1. Initialize NLP tools
stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()


# 2. Text preprocessing function
def preprocess_text(text):
    text = text.lower()

    # Remove special characters and punctuation
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    # Tokenization
    tokens = word_tokenize(text)

    # Preserve important question words
    important_words = {
        "what", "why", "how", "when", "where",
        "who", "which", "can", "will"
    }

    # Remove stopwords and apply stemming
    processed_words = [
        stemmer.stem(word)
        for word in tokens
        if word not in stop_words or word in important_words
    ]

    return " ".join(processed_words)


# 3. Load FAQ dataset
with open("intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)


questions = []
original_questions = []
responses = []
intents = []


# 4. Extract and preprocess FAQ patterns
for intent in data["intents"]:
    for pattern in intent["patterns"]:

        processed_question = preprocess_text(pattern)

        questions.append(processed_question)
        original_questions.append(pattern)
        responses.append(intent["responses"])
        intents.append(intent["tag"])


# 5. Validate FAQ dataset

if not data.get("intents"):
    raise ValueError("No intents found in dataset!")

for intent in data["intents"]:

    if not intent.get("tag"):
        raise ValueError("Intent tag is missing!")

    if not intent.get("patterns"):
        raise ValueError(
            f"No patterns found for {intent.get('tag')}"
        )

    if not intent.get("responses"):
        raise ValueError(
            f"No responses found for {intent.get('tag')}"
        )

if not questions:
    raise ValueError("No FAQ questions found in dataset!")

print("FAQ Dataset Validation Successful!")


# 6. Convert FAQ questions into TF-IDF vectors
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


# 7. Define question words to ignore during keyword matching
question_words = {
    "what", "whi", "how", "when", "where",
    "who", "which", "can", "will",
    "tell", "explain", "describ", "give", "inform"
}


# 8. Find the best response
def get_response(user_input):

    processed_input = preprocess_text(user_input)

    # Handle empty input
    if not processed_input.strip():
        return "Please enter a meaningful question."

    # Convert user input into TF-IDF vector
    user_vector = vectorizer.transform([processed_input])

    # Calculate cosine similarity
    similarities = cosine_similarity(
        user_vector,
        question_vectors
    )

    # Find the highest similarity score
    best_match = similarities.argmax()
    best_score = float(similarities[0][best_match])

    # Display top 3 matching questions
    top_matches = similarities[0].argsort()[::-1][:3]

    print("\n--- Top 3 Matches ---")

    for index in top_matches:
        print(
            original_questions[index],
            "->",
            round(float(similarities[0][index]), 3)
        )

    # Display similarity analysis
    print("\n--- Similarity Analysis ---")
    print("Original Input:", user_input)
    print("Processed Input:", processed_input)
    print("Best Matching Question:", original_questions[best_match])
    print("Similarity Score:", round(best_score, 3))
    print("Detected Intent:", intents[best_match])

    # 9. Check meaningful word overlap
    input_words = set(processed_input.split()) - question_words

    matched_words = (
        set(questions[best_match].split()) - question_words
    )

    has_meaningful_match = bool(
        input_words.intersection(matched_words)
    )

    # Allow exact processed FAQ matches
    exact_match = processed_input in questions

    if not has_meaningful_match and not exact_match:
        return "Sorry, I don't understand that question."

    # 10. Apply similarity threshold
    if best_score < 0.2:
        return "Sorry, I don't understand that question."

    # 11. Return a random response
    return random.choice(responses[best_match])


# 12. Chatbot conversation loop
print("FAQ Chatbot is Ready!")
print("\nWelcome to CodeAlpha FAQ Chatbot!")
print("Type 'exit' to end the conversation.\n")


while True:

    user_input = input("You: ")

    if user_input.lower().strip() == "exit":
        print("Bot: Goodbye! Have a great day!")
        break

    answer = get_response(user_input)

    print("Bot:", answer)
