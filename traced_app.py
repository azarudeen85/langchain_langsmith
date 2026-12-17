from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4o-mini", openai_api_key=api_key)

prompts = ["red", "blue", "green"]
for p in prompts:
 print(llm.invoke(p).content)
