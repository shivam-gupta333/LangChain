from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()   

model=ChatOpenAI(model="gpt-4o")

user_input=input("You: ")
result=model.invoke(user_input)
print("AI: ",result.content)