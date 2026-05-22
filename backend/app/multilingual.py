from deep_translator import GoogleTranslator

SUPPORTED = {
    "english": "en",
    "kannada": "kn",
    "hindi": "hi",
    "malayalam": "ml",
    "telugu": "te"
}


def translate_text(text, target_lang):
    lang = SUPPORTED.get(target_lang.lower(), "en")

    return GoogleTranslator(
        source='auto',
        target=lang
    ).translate(text)