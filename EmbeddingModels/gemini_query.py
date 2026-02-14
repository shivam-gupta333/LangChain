from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embd=GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    dimentions=32
)
result=embd.embed_query("hello, how are you.")
print(str(result))

