from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint  
from dotenv import load_dotenv
load_dotenv()

llm=HuggingFaceEndpoint(repo_id="HuggingFaceH4/zephyr-7b-beta",task="text-generation")
model=ChatHuggingFace(llm=llm)

user_input=input("You: ")
result=model.invoke(user_input)
print("AI: ",result.content)    