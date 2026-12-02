import os 
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

my_api_key = os.getenv("GROK_API_KEY")
client = Groq(api_key=my_api_key)
prompt = "Explain how internet works"
role = "user"
message = {
    "role":role,
    "content" : prompt
}

response = client.chat.completions.create(model="openai/gpt-oss-120b",messages = [message])
print(response.choices[0].message.content)
