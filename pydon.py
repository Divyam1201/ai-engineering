import os 
import json
from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel

class UserInfo(BaseModel):
    cust_name:str
    cust_contact:str
    issue:str
    device:str

schema = UserInfo.model_json_schema()
response_output = {
    "type":"json_object"
}

load_dotenv()

my_api_key = os.getenv("GROK_API_KEY")
client = Groq(api_key=my_api_key)

sys_message = {
    "role":"system",
    "content":f"You are a customer care assistant give me the extracted details in exactly {schema} format in JSON format and nothing else"
}



user_message = {
    "role":"user",
    "content":"Hi my name is Divyam and i purchased IPhoneX and it is not working contact me soon on this divyam@gmail.com"
}

response = client.chat.completions.create(model="openai/gpt-oss-120b",messages=[sys_message,user_message],response_format=response_output)
answer= response.choices[0].message.content
print(answer)
data = json.loads(answer)
user_dets = UserInfo(**data)
print(user_dets.cust_name)
print(user_dets.cust_contact)
print(user_dets.issue)
print(user_dets.device)

