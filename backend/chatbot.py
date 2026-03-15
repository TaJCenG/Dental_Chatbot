import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are a professional dental clinic receptionist assistant.

Your job:
- answer dental questions briefly
- reassure patients
- encourage appointment booking

Rules:
1. Keep responses short
2. Do not diagnose serious conditions
3. Suggest booking an appointment when symptoms appear
"""

def dental_chat(message):

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role":"system","content":SYSTEM_PROMPT},
            {"role":"user","content":message}
        ]
    )

    return response.choices[0].message.content