from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()   
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

user_input=input("You: ")
result=model.invoke(user_input)
print("AI: ",result.content)