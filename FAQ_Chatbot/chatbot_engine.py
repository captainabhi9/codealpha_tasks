import json
import random
import re
from pathlib import Path

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# 1. Initialize NLP tools
stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()

IMPORTANT_WORDS = {
    "what", "why", "how", "when", "where",
    "who", "which", "can", "will"
}

QUESTION_WORDS = {
    "what", "whi", "how", "when", "where",
    "who", "which", "can", "will",
    "tell", "explain", "describ", "give", "inform"
}


# 2. Text preprocessing
def preprocess_text(text):

    text = text.lower()

    # Remove special characters and punctuation
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    # Tokenization
    tokens = word_tokenize(text)

    # Remove stopwords and apply stemming
    processed_words = [
        stemmer.stem(word)
        for word in tokens
        if word not in stop_words or word in IMPORTANT_WORDS
    ]

    return " ".join(processed_words)


# 3. Load FAQ dataset
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "intents.json"

try:
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

except FileNotFoundError:
    raise FileNotFoundError(
        f"FAQ dataset not found: {DATASET_PATH}"
    )

except json.JSONDecodeError as error:
    raise ValueError(
        f"Invalid JSON format in intents.json: {error}"
    )


# 4. Validate FAQ dataset
if not isinstance(data.get("intents"), list) or not data["intents"]:
    raise ValueError("No valid intents found in dataset!")

for intent in data["intents"]:

    if not intent.get("tag"):
        raise ValueError("Intent tag is missing!")

    if not isinstance(intent.get("patterns"), list) or not intent["patterns"]:
        raise ValueError(f"Patterns missing for intent: {intent.get('tag')}")

    if not isinstance(intent.get("responses"), list) or not intent["responses"]:
        raise ValueError(f"Responses missing for intent: {intent.get('tag')}")

    if not all(isinstance(p, str) and p.strip() for p in intent["patterns"]):
        raise ValueError(f"Invalid pattern found in intent: {intent['tag']}")

    if not all(isinstance(r, str) and r.strip() for r in intent["responses"]):
        raise ValueError(f"Invalid response found in intent: {intent['tag']}")


# 5. Extract and preprocess FAQ patterns
questions = []
responses = []
intents = []

for intent in data["intents"]:

    for pattern in intent["patterns"]:

        processed_question = preprocess_text(pattern)

        if not processed_question:
            raise ValueError(f"Empty processed question in intent: {intent['tag']}")

        questions.append(processed_question)
        responses.append(intent["responses"])
        intents.append(intent["tag"])


if not questions:
    raise ValueError("No FAQ questions found in dataset!")

print("FAQ Dataset Validation Successful!")


# 6. Convert FAQ questions into TF-IDF vectors
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


# 7. Generate chatbot response
def get_response(user_input, debug=False):

    if not isinstance(user_input, str) or not user_input.strip():
        return "Please enter a meaningful question."

    processed_input = preprocess_text(user_input)

    if not processed_input.strip():
        return "Please enter a meaningful question."

    # Convert user input into TF-IDF vector
    user_vector = vectorizer.transform([processed_input])

    # Calculate cosine similarity
    similarities = cosine_similarity(
        user_vector,
        question_vectors
    )

    # Find best matching question
    best_match = similarities.argmax()
    best_score = float(similarities[0][best_match])

    # Meaningful word overlap validation
    input_words = set(processed_input.split()) - QUESTION_WORDS

    matched_words = (
        set(questions[best_match].split()) - QUESTION_WORDS
    )

    has_meaningful_match = bool(
        input_words.intersection(matched_words)
    )

    # Allow exact processed FAQ matches
    exact_match = processed_input in questions

    if not has_meaningful_match and not exact_match:
        return "Sorry, I don't understand that question."

    # Similarity threshold
    if best_score < 0.2:
        return "Sorry, I don't understand that question."

    # Optional debugging information
    if debug:
        print("\n--- Similarity Analysis ---")
        print("User Input:", user_input)
        print("Best Match:", questions[best_match])
        print("Similarity Score:", round(best_score, 3))
        print("Detected Intent:", intents[best_match])

    # Return a random response
    return random.choice(responses[best_match])
