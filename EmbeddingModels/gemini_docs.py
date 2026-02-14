from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embd=GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    dimentions=32
)
doccument=[
    "hi, i am shivam",
    "hi,i am abhishekh",
    "hi, i am harshit"
]
result=embd.embed_documents(doccument)
print(str(result))
