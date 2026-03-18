import openai
import os

openai.api_key = os.getenv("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")

try:
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=10
    )
    print(response.choices[0].message.content)
except Exception as e:
    print("Error:", e)
