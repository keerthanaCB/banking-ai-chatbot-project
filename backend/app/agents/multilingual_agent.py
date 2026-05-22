from llm.multilingual_llm import (
    multilingual_llm,
    SUPPORTED_LANGUAGES
)

from utils.logger import log_message


LANGUAGE_CODES = {
    "english": "en",
    "hindi": "hi",
    "kannada": "kn",
    "telugu": "te",
    "tamil": "ta",
    "malayalam": "ml"
}


def detect_language(text: str):

    text = text.lower()

    if any(word in text for word in [
        "ನನ್ನ", "ಖಾತೆ", "ಬ್ಯಾಲೆನ್ಸ್"
    ]):
        return "kannada"

    elif any(word in text for word in [
        "मेरा", "बैलेंस", "खाता"
    ]):
        return "hindi"

    elif any(word in text for word in [
        "నా", "ఖాతా", "బ్యాలెన్స్"
    ]):
        return "telugu"

    elif any(word in text for word in [
        "என்", "கணக்கு", "இருப்பு"
    ]):
        return "tamil"

    return "english"


def translate_text(
    text: str,
    target_language: str = None
):

    # AUTO DETECT
    detected_language = detect_language(text)

    # IF NO TARGET GIVEN
    if not target_language:
        target_language = detected_language

    # VALIDATION
    if target_language not in SUPPORTED_LANGUAGES:

        return {
            "error": "Unsupported language"
        }

    # TRANSLATE
    translated_text = multilingual_llm(
        text,
        target_language
    )

    log_message(
        "logs/chat_logs.json",
        f"MULTILINGUAL_AGENT | Source: {detected_language} | Target: {target_language}"
    )

    return {
        "agent": "multilingual_agent",
        "source_text": text,
        "detected_language": detected_language,
        "target_language": target_language,
        "translated_text": translated_text
    }