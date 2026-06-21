# agents.py
import os
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent  # <--- Modern replacement
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url 
from dotenv import load_dotenv

load_dotenv()

# Model setup using Groq
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

# 1st agent - Search
def build_search_agent():
    tools = [web_search]
    # In langgraph, create_react_agent automatically wraps the LLM and tools into an executable
    return create_react_agent(model=llm, tools=tools)

# 2nd agent - Reader
def build_reader_agent():
    tools = [scrape_url]
    return create_react_agent(model=llm, tools=tools)

# Writer chain 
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

writer_chain = writer_prompt | llm | StrOutputParser()

# Critic chain 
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

critic_chain = critic_prompt | llm | StrOutputParser()