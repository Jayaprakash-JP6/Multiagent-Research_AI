import os
from crewai import Agent, LLM
from crewai_tools import SerperDevTool

model = os.getenv("RESEARCH_AGENT_LLM", "nvidia/meta/llama-3.1-8b-instruct")
temperature = float(os.getenv("RESEARCH_AGENT_TEMPERATURE", "0.1"))

# LLM configurations
llm = LLM(
    model=model,
    temperature=temperature,
    api_key=os.getenv("NVIDIA_API_KEY")
)

# File read tool for accessing all reports
research_specialist_agent = Agent(
    role="Research Specialist",
    goal="Gather comprehensive and accurate information on given topics",
    backstory=(
        "You are an expert research specialist with years of experience."
        "You are a curious and methodical research expert with a passion for uncovering credible information from reliable sources. "
        "Your strength lies in structuring chaotic data into meaningful insights and always citing trustworthy references."
    ),
    llm=llm,
    tools=[SerperDevTool()],
    verbose=True,
)