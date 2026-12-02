import os 
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

my_api_key = os.getenv("GROK_API_KEY")
client = Groq(api_key=my_api_key)

# controlling the context of llm 
systemPrompt = {
    "role":"system",
    "content":"you are a dentist assistant. Do not entertain other question out of dental context"
}

userPrompt = {
    "role":"user",
    "content":"i am having high fever and i think it is bcoz of tooth ache"
}

# temp can be used for adding the randomness in the answer allowing a chance to less probablitiy of tokens to be produced in answer
temperature = 0

response = client.chat.completions.create(model="openai/gpt-oss-120b",messages=[systemPrompt,userPrompt],temperature=temperature)
print(response.choices[0].message.content)