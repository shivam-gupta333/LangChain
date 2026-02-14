from langchain_huggingface import HuggingFaceEmbeddings

embedding=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
doccument=[
    "hi, i am shivam",
    "hi,i am abhishekh",
    "hi, i am harshit"
]
vector=embedding.embed_documents(doccument)
print(str(vector))