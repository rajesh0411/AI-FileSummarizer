import os
import requests
import sys
from dotenv import load_dotenv
load_dotenv()


if len(sys.argv) < 2:
    print("Usage: python3 AI-FileSummarizer.py <filename>")
    sys.exit()
filename = sys.argv[1]
api_key = os.getenv("OPENAI_API_KEY")

try:
    with open(f"{filename}","r") as info:
        contents = info.read()
except FileNotFoundError:
    print("File not found. Please check the path and try again")
    exit()
response = requests.post(
"https://api.openai.com/v1/chat/completions",
headers ={
    "Authorization" : f"Bearer {api_key}",
    "Content-Type" : "application/json"
},
json = {
    "model" : "gpt-4o-mini",
    "messages" : [
        {"role" : "user" , "content" : f"Summarize this text in 3 scentenses : \n\n {contents}"}
    ]
}
)

data = response.json()
summary = (data["choices"][0]["message"]["content"])
print(summary)

with open("summary.txt", "w") as file:
    file.write(summary)
