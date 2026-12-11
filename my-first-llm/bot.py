import os
from datetime import datetime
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
        "content": "you are god mentor"
    }
]
MAX_HISTORY = 6
HISTORY_FILE="chat_history.json"
def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

tools=[
    {
        "type"="function",
        "function"={
            "name"="get_current_time",
            "description"="get the current time ",
            "parameters"={
                "type"="object",
                "proprties"={},
                "required"=[]
            }
        }
    }
]
if os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE,"r" , encoding="utf-8") as f:
        messages=json.load(f)


while True:
    user_input= input("You: ")
    if user_input.lower()=="exit":
       print("thanks for chatting good bye ")
       break
    messages.append({"role":"user", "content":user_input})
    recent_messages= [messages[0]] + messages[-MAX_HISTORY:]
    response=client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=recent_messages,
        stream=False,

    )
    # aireply=response.choices[0].message.content
    # print(f"\nmentor:{aireply}\n")

    print("\n mentor:", end=" ",flush=True)
    aireply=""
    for chunk in response:
        piece=chunk.choices[0].delta.content or ""
        print(piece , end= "", flush=True)
        aireply+=piece
    print("\n")

            
            

    messages.append({"role":"assistant","content":aireply})
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages,f,indent=10)

    

