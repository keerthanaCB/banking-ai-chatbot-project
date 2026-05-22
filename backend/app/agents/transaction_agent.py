from llm.transaction_llm import (
    transaction_llm,
    TRANSACTION_KEYWORDS
)

from utils.logger import log_message


def transaction_analysis(query: str):

    query_lower = query.lower()

    matched_keywords = []

    for keyword in TRANSACTION_KEYWORDS:

        if keyword in query_lower:
            matched_keywords.append(keyword)

    response = transaction_llm(query)

    log_message(
        "logs/chat_logs.json",
        f"TRANSACTION_AGENT | Query: {query}"
    )

    return {
        "agent": "transaction_agent",
        "matched_keywords": matched_keywords,
        "analysis": response
    }