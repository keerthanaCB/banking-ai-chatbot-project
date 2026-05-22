import json


# =====================================================
# LOAD USERS
# =====================================================

with open(

    "app/datasets/users.json",

    "r",

    encoding="utf-8"

) as f:

    users = json.load(f)


# =====================================================
# FIND USER BY NAME
# =====================================================

def find_user(username):

    for key, value in users.items():

        if (

            value["name"]
            .lower()
            ==
            username.lower()
        ):

            return value

    return None


# =====================================================
# ACCOUNT AGENT
# =====================================================

def account_details(user_id, query):

    query = query.lower().strip()


    # =====================================================
    # FIND USER
    # =====================================================

    user = find_user(user_id)


    if not user:

        return {

            "response":

            "User account not found ❌",

            "intent":

            "unknown",

            "status":

            "failed"
        }


    # =====================================================
    # GREETINGS
    # =====================================================

    greetings = [

        "hi",

        "hii",

        "hiii",

        "hello",

        "hey",

        "hlo"
    ]


    if query in greetings:

        return {

            "response":

            f"""

Hello {user['name']} 👋

Welcome to AI Banking Assistant.

How can I help you today?

• Account Details
• Account Number
• Account Balance
• Account Status

            """,

            "intent":

            "greeting",

            "status":

            "success"
        }


    # =====================================================
    # ACCOUNT NUMBER
    # =====================================================

    if "account number" in query:

        return {

            "response":

            f"""

Dear {user['name']} 👋

Your Account Number is:

{user['account_number']}

            """,

            "intent":

            "account_number",

            "status":

            "success"
        }


    # =====================================================
    # BALANCE
    # =====================================================

    if "balance" in query:

        return {

            "response":

            f"""

Dear {user['name']} 👋

Your Available Balance is:

₹{user['balance']}

            """,

            "intent":

            "balance",

            "status":

            "success"
        }


    # =====================================================
    # FULL DETAILS
    # =====================================================

    if (

        "details" in query

        or

        "account" in query
    ):

        return {

            "response":

            f"""

Dear {user['name']} 👋

Account Number:
{user['account_number']}

Available Balance:
₹{user['balance']}

Thank you for banking with us.

            """,

            "intent":

            "full_details",

            "status":

            "success"
        }


    # =====================================================
    # UNKNOWN
    # =====================================================

    return {

        "response":

        "Sorry, I could not understand your request.",

        "intent":

        "unknown",

        "status":

        "failed"
    }