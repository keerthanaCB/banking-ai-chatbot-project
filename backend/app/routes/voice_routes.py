# =====================================================
# app/routes/voice_routes.py
# =====================================================

from fastapi import APIRouter

from app.routes.chatbot_routes import (

    load_users,

    find_user,

    financial_advisor
)


router = APIRouter()


# =====================================================
# VOICE ROUTE
# =====================================================

@router.post("/voice")
async def voice_assistant(data: dict):

    try:

        # =============================================
        # DATA
        # =============================================

        text = data.get(

            "text",

            ""
        )


        username = data.get(

            "username",

            ""
        )


        # =============================================
        # FIND USER
        # =============================================

        user_key, user = find_user(

            username
        )


        if not user:

            return {

                "response":

                "User not found ❌"
            }


        # =============================================
        # ACCOUNT BALANCE
        # =============================================

        if "balance" in text.lower():

            return {

                "response":

                f"""

Hello {user['name']}

Your current account balance is

₹{user['balance']}

                """
            }


        # =============================================
        # ACCOUNT NUMBER
        # =============================================

        if "account number" in text.lower():

            return {

                "response":

                f"""

Hello {user['name']}

Your account number is

{user['account_number']}

                """
            }


        # =============================================
        # FINANCIAL AI
        # =============================================

        ai_response = financial_advisor(

            user,

            text
        )


        return {

            "response":

            ai_response
        }


    except Exception as e:

        return {

            "response":

            str(e)
        }