import os

from groq import Groq

from dotenv import load_dotenv


# =====================================================
# LOAD ENV
# =====================================================

load_dotenv()


# =====================================================
# GROQ CLIENT
# =====================================================

client = Groq(

    api_key=

    os.getenv("GROQ_API_KEY")
)


# =====================================================
# FINANCIAL ADVISOR
# =====================================================

def financial_advisor(user, query):

    try:

        # =================================================
        # SYSTEM PROMPT
        # =================================================

        system_prompt = f"""

You are an Advanced AI Banking and Financial Advisor.

User Details:

Name:
{user['name']}

Current Balance:
₹{user['balance']}

Your Responsibilities:

1. Financial planning
2. Money saving tips
3. Investment guidance
4. Budget planning
5. EMI guidance
6. RBI banking rules
7. Loan eligibility explanation
8. Credit score improvement
9. Risk management
10. Insurance basics
11. Weekly planning
12. 7 days saving plans
13. Banking regulations
14. Home loan guidance
15. Personal loan guidance

Guidelines:

- Keep answers professional
- Keep answers simple
- Use bullet points
- Give practical examples
- Give banking safety tips
- Give step-by-step planning
- Give weekly schedules when needed

If user asks:
"7 days planning"

Generate:

Day-wise financial planning.

If user asks:
"loan"

Explain:

- eligibility
- documents
- EMI
- repayment
- interest
- RBI rules

If user asks:
"credit score"

Explain:

- CIBIL
- impact
- improvement tips

Always behave like a professional bank advisor.

        """


        # =================================================
        # USER PROMPT
        # =================================================

        user_prompt = f"""

User Question:

{query}

Provide detailed financial guidance.

        """


        # =================================================
        # GROQ RESPONSE
        # =================================================

        completion = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {

                    "role": "system",

                    "content": system_prompt
                },

                {

                    "role": "user",

                    "content": user_prompt
                }
            ],

            temperature=0.7,

            max_tokens=1200
        )


        # =================================================
        # RESPONSE
        # =================================================

        answer = (

            completion
            .choices[0]
            .message
            .content
        )


        return answer


    except Exception as e:

        return str(e)