from openai import OpenAI
import os
from dotenv import load_dotenv


load_dotenv()

OPENAI_API_KEY=os.environ["OPENAI_API_KEY"]

client= OpenAI()

question=input("User: ")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    max_tokens=50,#no of tokens in the output
    n=1,#number of responses
    temperature=0,#randomness of the responses
    messages=[
        {"role":"user","content":question}
    ]
)

for choice in response.choices:
    print("AI: ",choice.message.content)