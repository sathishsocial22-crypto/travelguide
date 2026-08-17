#import os
import streamlit as st
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

llm=ChatOllama(model="llama3.2")
load_dotenv()

prompt_template = PromptTemplate(
    input_variables=["country", "no_of_paras", "language"],
    template="""You are an expert in traditional cuisines.
    You provide information about a specific dish from a specific country.
    Avoid giving information about fictional places. If the country is fictional
    or non-existent answer: I don't know.
    Answer the question: What is the traditional cuisine of {country}?
    Answer in {no_of_paras} short paras in {language}
    """
)

st.title('Ask anything')
country = st.text_input("Enter your country")
no_of_paras = st.text_input("Enter your number of paras")
#language = st.text_input("Enter your language")
language = st.selectbox("Select a language", ["English", "Tamil","German"])
if language:
    response = llm.invoke(prompt_template.format(country=country,no_of_paras=no_of_paras,language=language))
    st.write(response.content)

