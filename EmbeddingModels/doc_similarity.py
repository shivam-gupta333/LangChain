from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
load_dotenv()

embedding=GoogleGenerativeAIEmbeddings(model="models/embedding-001",dimensions=300)

document=[
    "shivam is a student of acet",
    "abhishekh is a student of acet",
    "harshit is a student of acet",
    "rishabh is a student of acet",
    "bharat is a student of acet"
]

query="tell me about bharat"

doc_embedding=embedding.embed_documents(document)
query_embedding=embedding.embed_query(query)

scores=cosine_similarity([query_embedding],doc_embedding)
index,score=sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]
print(query)
print(document[index])
print("similarity score is :",score)

