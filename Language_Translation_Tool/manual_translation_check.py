from deep_translator import MyMemoryTranslator

translator = MyMemoryTranslator(
    source="en-GB",
    target="hi-IN"
)

texts = [
    "Hello",
    "Good morning",
    "How are you?"
]

for text in texts:
    result = translator.translate(text)
    print(text, "->", result)