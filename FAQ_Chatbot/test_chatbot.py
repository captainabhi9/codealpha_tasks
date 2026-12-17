
from chatbot_engine import get_response

test_questions = [
    "What is CodeAlpha?",
    "Tell me about CodeAlpha",
    "What does CodeAlpha do?",
    "What is an internship?",
    "Tell me about internship",
    "Will I get a certificate?",
    "How can I get my certificate?",
    "Hello",
    "Hey",
    "Goodbye",
    "What is quantum physics?",
    "How to cook food?"
]

print("===== CHATBOT TESTING =====")

for question in test_questions:

    response = get_response(question)

    print("\nQuestion:", question)
    print("Response:", response)
