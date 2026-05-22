
# app/models/transaction_model.py

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


# ---------------------------------------------------
# Main Transaction Model
# ---------------------------------------------------

class Transaction(BaseModel):
    transaction_id: str
    sender_username: str
    receiver_username: Optional[str] = None

    merchant: Optional[str] = None

    amount: float

    transaction_type: str
    # UPI / CARD / IMPS / NEFT / RTGS

    category: Optional[str] = None
    # Food / Shopping / Travel / Electronics

    description: Optional[str] = None

    status: str
    # SUCCESS / FAILED / PENDING / UNDER_REVIEW

    fraud_score: Optional[int] = 0

    timestamp: datetime


# ---------------------------------------------------
# Transfer Request Model
# ---------------------------------------------------

class TransferRequest(BaseModel):
    sender_username: str
    receiver_username: str
    amount: float
    note: Optional[str] = None


# ---------------------------------------------------
# Transaction History Request
# ---------------------------------------------------

class TransactionHistoryRequest(BaseModel):
    username: str


# ---------------------------------------------------
# Fraud Detection Request
# ---------------------------------------------------

class FraudCheckRequest(BaseModel):
    username: str
    amount: float
    merchant: Optional[str] = None


# ---------------------------------------------------
# Scheduler Payment Request
# ---------------------------------------------------

class ScheduledPaymentRequest(BaseModel):
    username: str
    receiver_username: str

    amount: float

    schedule_time: str
    # tomorrow evening
    # after 1 hour
    # next monday 10am

    note: Optional[str] = None


# ---------------------------------------------------
# Chat Transaction Query
# ---------------------------------------------------

class ChatTransactionRequest(BaseModel):
    username: str
    message: str


# ---------------------------------------------------
# Voice Transaction Request
# ---------------------------------------------------

class VoiceTransactionRequest(BaseModel):
    username: str
    voice_text: str


# ---------------------------------------------------
# Example Object
# ---------------------------------------------------

sample_transaction = {
    "transaction_id": "TXN1001",
    "sender_username": "rahul",
    "receiver_username": "priya",
    "merchant": "Amazon",
    "amount": 1299,

    "transaction_type": "UPI",

    "category": "Shopping",

    "description": "Wireless Mouse Purchase",

    "status": "SUCCESS",

    "fraud_score": 2,

    "timestamp": "2026-05-16T09:00:00"
}

