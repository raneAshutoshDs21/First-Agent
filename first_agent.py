import os
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_core.tools import tool

os.environ["GROQ_API_KEY"] = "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"

@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b

@tool
def word_count(text: str) -> int:
    """Count the number of words in a given text."""
    return len(text.split())

llm=ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)

agent=create_agent(
    model=llm,
    tools=[add_numbers, word_count],
    system_prompt="You are a helpful assistant. Use the tools you have access to whenever they can help answer the user's question"
)

question="What's 42+58? Also how many words are in the sentence 'The quick brown fox jumps over the lazy dog'?"
result=agent.invoke({"messages":[{"role":"user","content":question}]})

print(result["messages"][-1].content)



