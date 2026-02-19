# AI Research Assistant

Multi-agent AI system for automated research, analysis, and report generation using CrewAI and NVIDIA NIM.

## Features

- Automated web research with Serper API
- Intelligent data analysis and insights
- Professional report generation
- Quality assurance automation
- Streamlit web interface
- Multiple NVIDIA NIM LLM support

## Tech Stack

- CrewAI, NVIDIA NIM, Serper API, Streamlit, Python 3.8+

## Setup

### 1. Clone & Install

```bash
git clone https://github.com/yourusername/ai-research-assistant.git
cd ai-research-assistant
pip install -r requirements.txt
```

### 2. Environment Variables

Create `.env`:

```env
NVIDIA_NIM_API_KEY=your_key
SERPER_API_KEY=your_key

# Optional: Custom models
RESEARCH_AGENT_LLM=nvidia_nim/meta/llama-nemotron-super
ANALYST_AGENT_LLM=nvidia_nim/meta/llama-3.1-70b-instruct
WRITER_AGENT_LLM=nvidia_nim/deepseek-ai/deepseek-v3
QA_AGENT_LLM=nvidia_nim/meta/llama-nemotron-ultra
```

### 3. Verify

```bash
python test_setup.py
```

## Usage

**Web Interface:**
```bash
streamlit run app.py
```

**CLI:**
```bash
python main.py
```

## Project Structure

```
ai-research-assistant/
├── agents/              # AI agents
├── tasks/               # Agent tasks
├── reports/             # Generated reports
├── crew.py              # Main orchestration
├── app.py               # Web interface
└── .env                 # Configuration
```

## Agent Pipeline

Research → Analysis → Writing → Quality Assurance

## Supported Models

- Llama Nemotron Ultra/Super (best for agents)
- Llama 3.1 (405B, 70B, 8B)
- DeepSeek-V3.1
- Mistral Models

## Requirements

- Python 3.8+
- NVIDIA NIM API Key
- Serper API Key

## Troubleshooting

```bash
# Verify setup
python test_setup.py

# Update packages
pip install --upgrade crewai crewai-tools

# Check reports folder has write permissions
```

## Documentation

- [CrewAI](https://docs.crewai.com/)
- [NVIDIA NIM](https://build.nvidia.com/)
- [Serper API](https://serper.dev/)
