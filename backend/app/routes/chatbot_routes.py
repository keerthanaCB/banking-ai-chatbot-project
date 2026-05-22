from fastapi import APIRouter

import json
import os

from groq import Groq
from dotenv import load_dotenv


# =========================================================
# LOAD ENV
# =========================================================

load_dotenv()


# =========================================================
# GROQ CLIENT
# =========================================================

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


router = APIRouter()


# =========================================================
# USERS FILE
# =========================================================

USERS_FILE = "app/datasets/users.json"


# =========================================================
# LOAD USERS
# =========================================================

def load_users():

    if os.path.exists(USERS_FILE):

        with open(
            USERS_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    return {}


# =========================================================
# SAVE USERS
# =========================================================

def save_users(users):

    with open(
        USERS_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            users,
            f,
            indent=4
        )


# =========================================================
# FIND USER
# =========================================================

def find_user(username):

    users = load_users()

    for key, value in users.items():

        if value["name"].lower() == username.lower():

            return key, value

    return None, None


# =========================================================
# FINANCIAL ADVISOR
# =========================================================

def financial_advisor(user, query, language):

    try:

        system_prompt = f"""

You are an Advanced AI Banking and Financial Advisor.

IMPORTANT RULES:

- Reply ONLY in {language}
- NEVER change language

Customer Name:
{user['name']}

Current Balance:
₹{user['balance']}

You help with:

1. Savings advice
2. Investments
3. EMI
4. Loans
5. RBI rules
6. Budget planning
7. Credit score
8. Insurance
9. Tax
10. Financial planning
11. Weekly planning
12. 7 days money saving plans

Guidelines:

- Keep response short
- Use bullet points
- Explain simply
- Be professional

        """

        completion = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {
                    "role": "system",
                    "content": system_prompt
                },

                {
                    "role": "user",
                    "content": query
                }
            ],

            temperature=0.7,
            max_tokens=1200
        )

        return (
            completion
            .choices[0]
            .message
            .content
        )

    except Exception as e:

        return str(e)


# =========================================================
# CHATBOT
# =========================================================

@router.post("/chat")
async def chatbot(data: dict):

    try:

        username = data.get(
            "username",
            ""
        ).strip()

        message = data.get(
            "message",
            ""
        ).lower().strip()


        # =====================================================
        # FIND USER
        # =====================================================

        user_key, user = find_user(username)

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


        if (

            message in greetings

            or "ನಮಸ್ಕಾರ" in message
            or "ಹಾಯ್" in message
            or "नमस्ते" in message
            or "வணக்கம்" in message
            or "హలో" in message

        ):

            return {

                "response":

                f"""

Hello {user['name']} 👋

Welcome to AI Banking Assistant.

Supported Languages:
English | ಕನ್ನಡ | हिंदी | தமிழ் | తెలుగు

How can I help you today?

                """,

                "intent":

                "greeting",

                "status":

                "success"
            }


        # =====================================================
        # ACCOUNT NUMBER
        # =====================================================

        if (

            "account number" in message
            or "ಖಾತೆ ಸಂಖ್ಯೆ" in message
            or "खाता नंबर" in message
            or "கணக்கு எண்" in message
            or "ఖాతా నంబర్" in message

        ):

            return {

                "response":

                f"""

🏦 Account Information

Dear {user['name']} 👋

Your Account Number:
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

        if (

            "balance" in message
            or "account balance" in message

            or "ಬ್ಯಾಲೆನ್ಸ್" in message
            or "ಖಾತೆ ಬ್ಯಾಲೆನ್ಸ್" in message

            or "बैलेंस" in message

            or "இருப்பு" in message

            or "బ్యాలెన్స్" in message

        ):

            return {

                "response":

                f"""

Hello {user['name']} 👋

Your current account balance is displayed above 🔐

Thank you for banking with us 🏦

                """,

                "balance": user["balance"],

                "intent":

                "balance",

                "status":

                "success"
            }


        # =====================================================
        # ACCOUNT DETAILS
        # =====================================================

        if (

            "details" in message
            or "account details" in message

            or "ವಿವರ" in message
            or "ಖಾತೆ ವಿವರ" in message

            or "जानकारी" in message
            or "खाता विवरण" in message

            or "விவரம்" in message

            or "వివరాలు" in message

        ):

            return {

                "response":

                f"""

🏦 Account Details

Customer Name:
{user['name']}

Account Number:
{user['account_number']}

Available Balance:
₹ {int(user['balance'])}

Account Status:
Active ✅

                """,

                "balance": user["balance"],

                "intent":

                "details",

                "status":

                "success"
            }


        # =====================================================
        # TRANSFER MONEY
        # =====================================================

        if message.startswith("transfer"):

            parts = message.split()

            if len(parts) != 3:

                return {

                    "response":

                    """

Use Format:

transfer username amount

Example:
transfer Rahul 500

                    """,

                    "intent":

                    "transfer",

                    "status":

                    "failed"
                }

            receiver_name = parts[1]

            amount = float(parts[2])

            users = load_users()

            receiver_key = None
            receiver_user = None

            for key, value in users.items():

                if value["name"].lower() == receiver_name.lower():

                    receiver_key = key
                    receiver_user = value

            if not receiver_user:

                return {

                    "response":

                    "Receiver account not found ❌",

                    "intent":

                    "transfer",

                    "status":

                    "failed"
                }

            if user["balance"] < amount:

                return {

                    "response":

                    "Insufficient balance ❌",

                    "intent":

                    "transfer",

                    "status":

                    "failed"
                }

            users[user_key]["balance"] -= amount
            users[receiver_key]["balance"] += amount

            save_users(users)

            return {

                "response":

                f"""

✅ Money Transfer Successful

Sender:
{user['name']}

Receiver:
{receiver_user['name']}

Transferred Amount:
₹ {amount}

Remaining Balance:
₹ {int(users[user_key]['balance'])}

                """,

                "balance": users[user_key]["balance"],

                "intent":

                "transfer",

                "status":

                "success"
            }


        # =====================================================
        # FINANCIAL ADVISOR
        # =====================================================

        advisor_keywords = [

            "investment",
            "invest",
            "saving",
            "save",
            "budget",
            "finance",
            "financial",
            "financial advice",
            "financial advisor",
            "money advice",
            "loan",
            "emi",
            "credit score",
            "insurance",
            "tax",
            "sip",
            "planning",
            "weekly plan",
            "7 days plan",
            "save money",
            "money saving",
            "expense",
            "expenses",
            "salary management",
            "emergency fund",
            "retirement",
            "mutual fund",
            "stock market",
            "banking advice",
            "wealth",
            "cashflow",
            "income",
            "financial freedom",

            "ಹೂಡಿಕೆ",
            "ಉಳಿತಾಯ",
            "ಸಾಲ",
            "ಹಣಕಾಸು",
            "ಹಣ ಉಳಿಸುವ",
            "ಯೋಜನೆ",
            "ಬಜೆಟ್",
            "ಹಣ ಉಳಿಸಿ",
            "ಖರ್ಚು",
            "ಸಂಬಳ",
            "ತುರ್ತು ನಿಧಿ",

            "निवेश",
            "बचत",
            "ऋण",
            "पैसे बचाओ",
            "योजना",
            "बजट",
            "खर्च",

            "முதலீடு",
            "சேமிப்பு",
            "பட்ஜெட்",
            "திட்டம்",

            "పెట్టుబడి",
            "పొదుపు",
            "బడ్జెట్",
            "ప్లాన్"
        ]


        if any(

            keyword in message

            for keyword in advisor_keywords
        ):

            language = "English"


            # Kannada
            if any(

                char in message

                for char in

                "ಅಆಇಈಉಊಎಏಐಒಓಕಖಗಘಚಜಟಠಡಢತಥದಧನಪಫಬಭಮಯರಲವಶಷಸಹಳ"

            ):

                language = "Kannada"


            # Hindi
            elif any(

                char in message

                for char in

                "अआइईउऊएऐओऔकखगघचछजझटठडढतथदधनपफबभमयरलवशषसह"

            ):

                language = "Hindi"


            # Tamil
            elif any(

                char in message

                for char in

                "அஆஇஈஉஊஎஏஐஒஓகஙசஜடணதநபமயரலவழளறன"

            ):

                language = "Tamil"


            # Telugu
            elif any(

                char in message

                for char in

                "అఆఇఈఉఊఎఏఐఒఓకఖగఘచజటడతదనపబమయరలవశసహ"

            ):

                language = "Telugu"


            response = financial_advisor(
                user,
                message,
                language
            )

            return {

                "response":

                f"""

🏦 AI Financial Advisor

{response}

                """,

                "intent":

                "financial_advisor",

                "status":

                "success"
            }


        # =====================================================
        # UNKNOWN
        # =====================================================

        return {

            "response":

            """

Sorry 😔

I could not understand your request.

You can ask:

• Account Balance
• Account Details
• Transfer Money
• Investment Advice
• Loan Information
• EMI Details
• Credit Score Tips

Supported Languages:
English | ಕನ್ನಡ | हिंदी | தமிழ் | తెలుగు

            """,

            "intent":

            "unknown",

            "status":

            "failed"
        }


    except Exception as e:

        return {

            "response":

            str(e),

            "intent":

            "error",

            "status":

            "failed"
        } 
        