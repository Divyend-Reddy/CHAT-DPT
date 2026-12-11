import os
from dotenv import load_dotenv 
from openai import OpenAI
import json
load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("GROQ_API_KEY"),
)
messages = [
    {
        "role": "system",
        "content": "You are Divi's helpful coding tutor. Always remember and repeat any personal details, numbers, or facts the user shares with you during this conversation."
    }
]
HISTORY_FILE="chat_history.json"
if os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE,"r" , encoding="utf-8") as f:
        messages=json.load(f)


while True:
    user_input= input("You: ")
    if user_input.lower()=="exit":
       print("thanks for chatting good bye ")
       break
    messages.append({"role":"user", "content":user_input})
    response=client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,

    )
    aireply=response.choices[0].message.content
    print(f"\nmentor:{aireply}\n")
    messages.append({"role":"assistant","content":aireply})
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages,f,indent=10)

    

