import os
import textwrap
from crewai import Task
from agents.quality_assurance_ai import quality_assurance_agent
from tasks.analysis_task import analysis_task
from tasks.writing_task import writing_task

os.makedirs("reports", exist_ok=True)

quality_assurance_task = Task(
    agent=quality_assurance_agent,
    description=textwrap.dedent("""
                Perform comprehensive quality assurance on the final report for: {topic}

                Your tasks:
                1. Review the final report for completeness and accuracy
                2. Check grammar, spelling, and formatting consistency
                3. Verify logical flow and structure
                4. Ensure all claims are properly supported
                5. Assess overall readability and clarity
                6. Provide quality score and improvement recommendations

                Provide:
                - Overall quality score (1-10)
                - Detailed review across multiple dimensions:
                  * Content accuracy and completeness
                  * Structure and organization
                  * Grammar and style
                  * Readability and clarity
                - List of strengths
                - List of areas for improvement (if any)
                - Final approval status or required revisions
                """),
    expected_output="A comprehensive quality assurance report with scores, feedback, and approval status",
    context=[analysis_task, writing_task],
    output_file="reports/qa_report.md"
)
