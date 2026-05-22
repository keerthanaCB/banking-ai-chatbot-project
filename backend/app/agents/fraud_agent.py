from llm.fraud_llm import (
    fraud_llm,
    FRAUD_KEYWORDS
)

from utils.logger import log_message


HIGH_RISK_AMOUNT = 100000


def analyze_fraud(transaction_data: dict):

    matched_keywords = []

    text = str(transaction_data).lower()

    for keyword in FRAUD_KEYWORDS:

        if keyword in text:
            matched_keywords.append(keyword)

    amount = transaction_data.get("amount", 0)

    risk_level = "LOW"

    if amount > HIGH_RISK_AMOUNT:
        risk_level = "HIGH"

    llm_response = fraud_llm(str(transaction_data))

    log_message(
        "logs/fraud_logs.json",
        f"FRAUD_AGENT | Data: {transaction_data}"
    )

    return {
        "agent": "fraud_agent",
        "risk_level": risk_level,
        "matched_keywords": matched_keywords,
        "ai_analysis": llm_response
    }