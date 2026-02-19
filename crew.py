# Import all agents
from crewai import Crew, Process
from agents.research_ai import research_specialist_agent
from agents.analyst_ai import data_analyst_agent
from agents.content_ai import content_writer_agent
from agents.quality_assurance_ai import quality_assurance_agent

# Import all tasks
from tasks.research_task import research_task
from tasks.analysis_task import analysis_task
from tasks.writing_task import writing_task
from tasks.quality_assurance_task import quality_assurance_task

research_crew = Crew(
    agents=[
        research_specialist_agent,     # 1. Gathers information
        data_analyst_agent,            # 2. Analyzes patterns
        content_writer_agent,          # 3. Writes report
        quality_assurance_agent,       # 4. Reviews quality
    ],
    tasks=[
        research_task,                 # 1. Research phase
        analysis_task,                 # 2. Analysis phase
        writing_task,                  # 3. Writing phase
        quality_assurance_task,        # 4. QA phase
    ],
    process=Process.sequential,
    verbose=True,
    max_rpm=5,
    memory=False,
    cache=True,
)