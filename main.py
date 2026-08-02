from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

import os

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    response = client.chat.completions.create(
        model="openai/gpt-4.1-mini",
        max_tokens=200,
        messages=[
            {"role": "user", "content": question}
        ]
    )

    print("AI:", response.choices[0].message.content)