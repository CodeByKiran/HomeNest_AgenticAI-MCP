from mistralai.client import MistralClient
from mistralai.models.chat_completion import ChatMessage
import os

api_key = os.getenv("MISTRAL_API_KEY")

client = MistralClient(api_key=api_key)

def ask_mistral(prompt):

    response = client.chat(
        model="mistral-large-latest",
        messages=[
            ChatMessage(role="user", content=prompt)
        ]
    )

    return response.choices[0].message.content