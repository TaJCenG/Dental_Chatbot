from openai import OpenAI
import os
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=(OPENAI_API_KEY))

def ask_ai(question):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You are a dental clinic assistant."},
            {"role":"user","content":question}
        ]
    )

    return response.choices[0].message.content