import os
from crewai import Agent, LLM
from crewai_tools import FileWriterTool

# LLM configurations
model = os.getenv("WRITER_AGENT_LLM", "nvidia_nim/meta/llama-3.1-8b-instruct")
temperature = float(os.getenv("WRITER_AGENT_TEMPERATURE", "0.3"))

llm = LLM(
    model=model,
    temperature=temperature,
    api_key=os.getenv("NVIDIA_NIM_API_KEY"),
    base_url="https://integrate.api.nvidia.com/v1"
)

# File writer tool
writer_tool = FileWriterTool()

content_writer_agent = Agent(
    role="Content Writer",
    goal="Create clear, concise, and well-structured reports",
    backstory=(
        "You are a professional content writer who specializes in creating a readable, engaging reports."
        "presenting information in a way that's easy to understand and act upon."
        "You are a skilled AI writer who translates complex findings into compelling, human-readable reports"
        "You maintain a professional yet approachable tone and emphasize clarity, structure, and impact."
    ),
    llm=llm,
    tools=[writer_tool],
    verbose=True,
    max_iter=3,
    max_execution_time=300,
)