
from fastapi import HTTPException


fake_users_db = {
    "rahul": {
        "password": "1234",
        "account_number": "1001"
    },

    "priya": {
        "password": "5678",
        "account_number": "1002"
    },

    "vikram": {
        "password": "9999",
        "account_number": "1003"
    }
}


def authenticate_user(
    username: str,
    password: str
):

    user = fake_users_db.get(username)

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user["password"] != password:

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    return {
        "status": "SUCCESS",
        "message": "Login successful",
        "username": username,
        "account_number": user["account_number"]
    }


def register_user(data: dict):

    username = data.get("username")

    if username in fake_users_db:

        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    fake_users_db[username] = {
        "password": data.get("password"),
        "account_number": data.get("account_number")
    }

    return {
        "status": "SUCCESS",
        "message": "User registered successfully"
    }


