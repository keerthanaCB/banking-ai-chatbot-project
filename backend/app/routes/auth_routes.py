from fastapi import APIRouter

router = APIRouter()


# ------------------------------------------------
# FAKE USERS DATABASE
# ------------------------------------------------

fake_users = {

    "rahul": {
        "password": "1234",
        "account_number": "1001"
    },

    "manasa": {
        "password": "1111",
        "account_number": "1002"
    },

    "priya": {
        "password": "2222",
        "account_number": "1003"
    },

    "arjun": {
        "password": "3333",
        "account_number": "1004"
    },

    "kiran": {
        "password": "4444",
        "account_number": "1005"
    }
}


# ------------------------------------------------
# LOGIN API
# ------------------------------------------------

@router.post("/login")
async def login(data: dict):

    username = data.get(
        "username",
        ""
    ).lower()

    password = data.get(
        "password",
        ""
    )


    # --------------------------------------------
    # CHECK USER
    # --------------------------------------------

    if username in fake_users:

        user = fake_users[username]

        if user["password"] == password:

            return {
                "status": "SUCCESS",
                "message": "Login successful",
                "username": username,
                "account_number": user[
                    "account_number"
                ]
            }


    return {
        "status": "FAILED",
        "message": "Invalid credentials"
    }


# ------------------------------------------------
# REGISTER API
# ------------------------------------------------

@router.post("/register")
async def register(data: dict):

    username = data.get(
        "username",
        ""
    ).lower()

    if username in fake_users:

        return {
            "status": "FAILED",
            "message": "User already exists"
        }


    fake_users[username] = {

        "password": data.get("password"),

        "account_number": data.get(
            "account_number",
            "0000"
        )
    }


    return {
        "status": "SUCCESS",
        "message": "User registered successfully",
        "user": username
    }


# ------------------------------------------------
# PROFILE API
# ------------------------------------------------

@router.get("/profile/{username}")
async def profile(username: str):

    username = username.lower()

    if username not in fake_users:

        return {
            "status": "FAILED",
            "message": "User not found"
        }


    user = fake_users[username]

    return {
        "status": "SUCCESS",
        "username": username,
        "account_number": user[
            "account_number"
        ],
        "account_status": "ACTIVE"
    }
