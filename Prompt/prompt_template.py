from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate

load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

st.header("Research Tool")

paper_input=st.selectbox("Select Research Paper Name",["","Attention is all you need","Language model you need"])
style_input=st.selectbox("Select Explaination Style",["","Beginner-Friendly","Technical code-oriented","Methematical"])
length_input=st.selectbox("Select Explaination length",["","Short(1-2 paragraph)","Medium(3-5 paragraph)","Long(detailed explaination)"])

template=PromptTemplate(
    template="""
    please summarise the following paper titled "{paper_input}" with the following specification:
    Explaination Style: {style_input}
    Explaination length: {length_input} 
    """,
 input_variables=['paper_input','style_input','length_input'],
 validate_template=True
)


if st.button("summarize"):
    chain= template | model
    result=chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)

