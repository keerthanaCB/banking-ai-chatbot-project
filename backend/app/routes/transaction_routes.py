
# app/routes/transaction_routes.py

from fastapi import APIRouter
from app.models.transaction_model import Transaction

router = APIRouter()


@router.get("/transactions/{username}")
async def get_transactions(username: str):

    return {
        "username": username,
        "transactions": []
    }


@router.post("/transactions/add")
async def add_transaction(
    transaction: Transaction
):

    return {
        "status": "SUCCESS",
        "message": "Transaction added successfully",
        "transaction": transaction
    }


@router.get("/transactions/latest/{username}")
async def latest_transaction(username: str):

    return {
        "username": username,
        "latest_transaction": {
            "merchant": "Amazon",
            "amount": 1299
        }
    }

