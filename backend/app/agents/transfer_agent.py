from llm.transfer_llm import (
    transfer_llm,
    TRANSFER_KEYWORDS
)

from utils.logger import log_message


MAX_TRANSFER_LIMIT = 500000


def transfer_money(data: dict):

    matched_keywords = []

    query = str(data).lower()

    for keyword in TRANSFER_KEYWORDS:

        if keyword in query:
            matched_keywords.append(keyword)

    amount = data.get("amount", 0)

    transfer_status = "APPROVED"

    if amount > MAX_TRANSFER_LIMIT:
        transfer_status = "PENDING_MANUAL_VERIFICATION"

    ai_response = transfer_llm(str(data))

    log_message(
        "logs/transfer_logs.json",
        f"TRANSFER_AGENT | Data: {data}"
    )

    return {
        "agent": "transfer_agent",
        "status": transfer_status,
        "matched_keywords": matched_keywords,
        "ai_response": ai_response
    }