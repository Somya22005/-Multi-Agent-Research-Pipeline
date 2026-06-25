from langchain.agents import create_agent
import os 

from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai import ChatMistralAI
mistral=os.getenv("MISTRAL_API_KEY")
from langchain_groq import ChatGroq
groq_key = os.getenv("GROQ_API_KEY")

from rich import print
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search,fetch_page
x = os.getenv("MODEL_CHOICE", "b")
if x.lower() == 'a':
    model = ChatGroq(model="llama-3.3-70b-versatile", api_key=groq_key)
else:
    model = ChatMistralAI(model_name="mistral-small-2506", api_key=mistral)
#1st agent
def search_tool():
    return create_agent(
        model=model,
        tools=[web_search]
    )
 
#2nd agent
def reader__agent():
    return create_agent(
        model=model,
        tools=[fetch_page]
    )
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])



writer_chain=writer_prompt | model | StrOutputParser()

critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])
critic_chain= critic_prompt   |  model  |    StrOutputParser()