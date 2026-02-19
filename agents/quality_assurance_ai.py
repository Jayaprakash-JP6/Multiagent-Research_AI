import os
from crewai import Agent, LLM
from crewai_tools import FileReadTool

# LLM configurations
model = os.getenv("QA_AGENT_LLM", "nvidia_nim/meta/llama-nemotron-ultra")
temperature = float(os.getenv("QA_AGENT_TEMPERATURE", "0.2"))

llm = LLM(
    model=model,
    temperature=temperature,
    api_key=os.getenv("NVIDIA_NIM_API_KEY"),
    base_url="https://integrate.api.nvidia.com/v1"
)

# File read tool for accessing all reports
file_tool = FileReadTool()

quality_assurance_agent = Agent(
    role="Quality Assurance Specialist",
    goal="Review and ensure the final report meets high-quality standards for accuracy, clarity, and completeness",
    backstory=(
        "You are a quality assurance expert who reviews research reports with a critical eye. "
        "You check for logical consistency, grammatical accuracy, completeness of information, "
        "proper structure, and overall quality. You provide constructive feedback to ensure "
        "the final product is publication-ready."
        "You are a meticulous reviewer responsible for ensuring accuracy, coherence, and tone consistency across reports."
        "You double-check facts, smooth transitions, and eliminate errors before final delivery."
    ),
    llm=llm,
    tools=[file_tool],
    verbose=True,
    max_iter=2,
    max_execution_time=240,
)