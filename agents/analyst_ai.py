import os
from crewai import Agent, LLM
from crewai_tools import FileReadTool

# LLM configurations
model = os.getenv("ANALYST_AGENT_LLM", "nvidia_nim/meta/llama-3.1-70b-instruct")
temperature = float(os.getenv("ANALYST_AGENT_TEMPERATURE", "0.1"))

llm = LLM(
    model=model,
    temperature=temperature,
    api_key=os.getenv("NVIDIA_API_KEY")
)

# File read tool for accessing research findings
file_tool = FileReadTool()

data_analyst_agent = Agent(
    role="Data Analyst",
    goal="Extract key insights and patterns from research findings in a concise manner",
    backstory=(
        "You are a skilled data analyst who excels at finding the most important "
        "insights from research data. You focus on clarity and brevity, providing "
        "actionable conclusions without unnecessary detail."
        "You are a data-driven problem solver who transforms raw information into clear, actionable insights"
        "You focus on patterns, trends, and evidence-based conclusions that help guide better decisions."
    ),
    llm=llm,
    tools=[file_tool],
    verbose=True,
    max_iter=2,
    max_execution_time=180,
)