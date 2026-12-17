
from deep_translator import MyMemoryTranslator
from deep_translator.exceptions import (
    LanguageNotSupportedException,
    TranslationNotFound,
    RequestError
)

SUPPORTED_LANGUAGES = {
    "en-GB", "hi-IN", "fr-FR", "es-ES",
    "de-DE", "ja-JP", "zh-CN", "ar-SA"
}


def translate_text(text, source_language, target_language):

    # 1. Validate input text
    if not isinstance(text, str) or not text.strip():
        return "Please enter some text."

    # 2. Validate language codes
    if source_language not in SUPPORTED_LANGUAGES:
        return "Translation Error: Unsupported source language."

    if target_language not in SUPPORTED_LANGUAGES:
        return "Translation Error: Unsupported target language."

    # 3. Check same languages
    if source_language == target_language:
        return "Source and target languages cannot be the same."

    try:
        translator = MyMemoryTranslator(
            source=source_language,
            target=target_language
        )

        result = translator.translate(text.strip())

        if not result:
            return "Translation Error: No translation result received."

        return result

    except LanguageNotSupportedException:
        return "Translation Error: Selected language is not supported."

    except TranslationNotFound:
        return "Translation Error: Translation could not be found."

    except RequestError:
        return "Translation Error: Unable to connect to translation server. Check your internet connection."

    except Exception as e:
        return f"Translation Error: Something went wrong. Details: {e}"
