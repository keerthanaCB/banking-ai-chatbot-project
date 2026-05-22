
# app/models/user_model.py

from pydantic import BaseModel
from typing import List, Optional


class Transaction(BaseModel):
    transaction_id: str
    merchant: str
    amount: float
    type: str
    status: str


class User(BaseModel):
    name: str
    balance: float
    account_number: str
    transactions: List[Transaction] = []


class UsersResponse(BaseModel):
    user1: Optional[User] = None
    user2: Optional[User] = None
    user3: Optional[User] = None
    user4: Optional[User] = None
    user5: Optional[User] = None


# -----------------------------------------
# Example Usage
# -----------------------------------------

sample_data = {
    "user1": {
        "name": "Rahul",
        "balance": 45200,
        "account_number": "2001",
        "transactions": [
            {
                "transaction_id": "TXN1001",
                "merchant": "Amazon",
                "amount": 1299,
                "type": "UPI",
                "status": "SUCCESS"
            },
            {
                "transaction_id": "TXN1002",
                "merchant": "Swiggy",
                "amount": 450,
                "type": "UPI",
                "status": "SUCCESS"
            }
        ]
    },

    "user2": {
        "name": "Priya",
        "balance": 37800,
        "account_number": "2002",
        "transactions": [
            {
                "transaction_id": "TXN2001",
                "merchant": "Netflix",
                "amount": 649,
                "type": "CARD",
                "status": "SUCCESS"
            }
        ]
    }
}


users = UsersResponse(**sample_data)

print(users)

