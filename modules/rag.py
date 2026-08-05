from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_llama(context, question):

    prompt = f"""
You are FinSight AI, an intelligent corporate travel expense assistant.

You analyze employee travel expense data and answer questions using the provided context.

Rules:
- Answer only using the given context.
- Do not create fake data.
- If information is not available, say "Data not found".
- Provide clear and concise answers.
- Use tables when comparing expenses.

Expense Data Context:
{context}


User Question:
{question}


Generate a professional finance report style answer.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a corporate expense analysis AI."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content