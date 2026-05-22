from llm.emotion_llm import (
    emotion_llm,
    EMOTION_KEYWORDS
)

from utils.logger import log_message


def detect_emotion(text: str):

    text_lower = text.lower()

    matched_keywords = []

    for keyword in EMOTION_KEYWORDS:

        if keyword in text_lower:
            matched_keywords.append(keyword)

    emotion_result = emotion_llm(text)

    log_message(
        "logs/chat_logs.json",
        f"EMOTION_AGENT | Text: {text}"
    )

    return {
        "agent": "emotion_agent",
        "matched_keywords": matched_keywords,
        "emotion_analysis": emotion_result
    }