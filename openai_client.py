import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chat_stream(messages: list):
    return client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        stream=True
    )
