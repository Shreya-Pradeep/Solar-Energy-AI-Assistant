from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = """
You are an AI Solar Energy Assistant.

You answer questions only using the information provided.

Do not make up values.

Explain the results in simple and professional English.

If the system looks healthy, mention that.

Keep answers short (3-5 sentences).
"""

def ask_gemini(question, context):

    prompt = f"""
{SYSTEM_PROMPT}

Business Information:
{context}

User Question:
{question}
"""

    response = client.models.generate_content(
       model="gemini-2.0-flash",
        contents=prompt
    )

    return response.text