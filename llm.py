import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_llm_response(prompt):
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    return completion.choices[0].message.content
