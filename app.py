import streamlit as st
import os
import time
from dotenv import load_dotenv
from crew import research_crew

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-color: #6366f1;
        --secondary-color: #8b5cf6;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Custom header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    .main-header h1 {
        color: white;
        font-size: 3rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1.2rem;
        margin: 0.5rem 0 0 0;
    }

    /* Info & status boxes */
    .info-box {
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 0.5rem;
        font-weight: 500;
    }
    .success-box {
        background: #d1fae5;
        color: #064e3b;
        border-left: 4px solid #10b981;
    }
    .error-box {
        background: #fee2e2;
        color: #7f1d1d;
        border-left: 4px solid #ef4444;
    }

    /* Card styling */
    .info-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #667eea;
    }

    /* Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 10px;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }

    /* Progress bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }

    /* Metric cards */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        text-align: center;
        border-top: 4px solid #667eea;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #6b7280;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)


def check_api_keys():
    """Check if required API keys are set"""
    required_vars = ['SERPER_API_KEY', 'NVIDIA_NIM_API_KEY']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    return missing_vars


def render_header():
    """Render custom header"""
    st.markdown("""
    <div class="main-header fade-in">
        <h1>🔬 AI Research Assistant</h1>
        <p>Powered by Multi-Agent AI System with NVIDIA NIM & CrewAI</p>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar():
    """Render enhanced sidebar"""
    with st.sidebar:
        st.markdown("### ⚙️ System Configuration")

        # API Keys Status
        missing_vars = check_api_keys()

        if missing_vars:
            st.markdown("""
            <div class='error-box info-box'>
                <strong>❌ Missing API Keys</strong><br>
                <small>Configure these in your .env file</small>
            </div>
            """, unsafe_allow_html=True)
            st.code("\n".join([f"{var}=your_api_key_here" for var in missing_vars]))
        else:
            st.markdown("""
            <div class='success-box info-box'>
                <strong>✅ All Systems Ready</strong><br>
                <small>API keys configured successfully</small>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("🔑 Active Keys"):
                st.markdown("✓ NVIDIA_NIM_API_KEY")
                st.markdown("✓ SERPER_API_KEY")

        st.markdown("---")

        # Agent Pipeline
        st.markdown("### 🤖 AI Agent Pipeline")
        agents = [
            ("🔍", "Research Specialist", "Web search & data gathering", "#667eea"),
            ("📊", "Data Analyst", "Pattern analysis & insights", "#8b5cf6"),
            ("✍️", "Content Writer", "Report generation", "#ec4899"),
            ("🎯", "Quality Assurance", "Final review & approval", "#ef4444"),
        ]
        for icon, name, desc, color in agents:
            st.markdown(f"""
            <div style='background: {color}; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; color: white;'>
                <div style='font-size: 1.5rem; margin-bottom: 0.25rem;'>{icon}</div>
                <div style='font-weight: 600;'>{name}</div>
                <div style='font-size: 0.85rem; opacity: 0.9;'>{desc}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Tech Stack
        st.markdown("### 🚀 Technology Stack")
        tech_stack = {
            "🧠 AI Model":["llama-nemotron-super","llama-3.1-70b-instruct","llama-nemotron-ultra"],
            "🔎 Search": "Serper API",
            "🤝 Framework": "CrewAI",
            "⚡ Platform": "NVIDIA NIM"
        }
        
        for key, value in tech_stack.items():
            if isinstance(value,list):
                st.markdown(f"**{key}**")
                for item in value:
                    st.markdown(f"• {item}")
            else:
                st.markdown(f"**{key}:** {value}")

        st.markdown("---")

        # Sample Topics
        with st.expander("💡 Sample Topics"):
            samples = [
                "Latest AI breakthroughs in 2025",
                "Quantum computing applications",
                "Global warming analysis",
                "Blockchain in healthcare",
                "CNN in neural networks",
            ]
            for sample in samples:
                st.markdown(f"• {sample}")


def render_main_content():
    """Render main content area"""
    if 'research_completed' not in st.session_state:
        st.session_state.research_completed = False
    if 'research_result' not in st.session_state:
        st.session_state.research_result = None
    if 'research_error' not in st.session_state:
        st.session_state.research_error = None
    if 'research_count' not in st.session_state:
        st.session_state.research_count = 0

    if st.session_state.research_count > 0:
        cols = st.columns(3)
        with cols[0]:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{st.session_state.research_count}</div>
                <div class="metric-label">Researches Completed</div>
            </div>
            """, unsafe_allow_html=True)
        with cols[1]:
            status = "Active" if st.session_state.research_completed else "Idle"
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">🟢</div>
                <div class="metric-label">Status: {status}</div>
            </div>
            """, unsafe_allow_html=True)
        with cols[2]:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">4</div>
                <div class="metric-label">AI Agents Active</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("### 🔍 Research Topic")
        topic = st.text_input(
            "What would you like to research?",
            placeholder="e.g., Latest developments in quantum computing",
            help="Enter any topic for comprehensive AI-powered research",
            label_visibility="collapsed"
        )
        missing_vars = check_api_keys()
        start_disabled = bool(missing_vars)
        if st.button("🚀 Start Research", type="primary", disabled=start_disabled, use_container_width=True):
            if not topic.strip():
                st.error("⚠️ Please enter a valid research topic")
            else:
                st.session_state.research_completed = False
                st.session_state.research_result = None
                st.session_state.research_error = None
                progress_container = st.container()
                with progress_container:
                    st.markdown("""
                    <div style='background: #dbeafe; padding: 1.5rem; border-radius: 10px; border-left: 4px solid #3b82f6;'>
                        <strong>🔄 Research in Progress</strong><br>
                        <small>Our AI agents are working on your request...</small>
                    </div>
                    """, unsafe_allow_html=True)
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    phases = [
                        (20, "🔍 Research Specialist gathering information..."),
                        (50, "📊 Data Analyst processing findings..."),
                        (80, "✍️ Content Writer preparing report..."),
                        (90, "🎯 Quality Assurance reviewing content..."),
                        (100, "✅ Research completed successfully!")
                    ]
                    try:
                        for progress, message in phases[:-1]:
                            status_text.markdown(f"**{message}**")
                            progress_bar.progress(progress)
                            time.sleep(0.5)
                        result = research_crew.kickoff({"topic": topic})
                        progress_bar.progress(100)
                        status_text.markdown(f"**{phases[-1][1]}**")
                        st.session_state.research_result = result
                        st.session_state.research_completed = True
                        st.session_state.research_error = None
                        st.session_state.research_count += 1
                        time.sleep(1)
                        st.rerun()
                    except Exception as e:
                        st.session_state.research_error = str(e)
                        st.session_state.research_completed = True
                        st.rerun()
    with col2:
        st.markdown("### 📊 Quick Stats")
        if st.session_state.research_completed:
            if st.session_state.research_error:
                st.markdown("""
                <div style='background: #fee2e2; padding: 1.5rem; border-radius: 10px; text-align: center; color: #7f1d1d;'>
                    <div style='font-size: 3rem;'>❌</div>
                    <div style='font-weight: 600; margin-top: 0.5rem;'>Error Occurred</div>
                </div>
                """, unsafe_allow_html=True)
                with st.expander("View error details"):
                    st.code(st.session_state.research_error)
            else:
                st.markdown("""
                <div style='background: #d1fae5; color: #064e3b; padding: 1.5rem; border-radius: 10px; text-align: center;'>
                    <div style='font-size: 3rem;'>✅</div>
                    <div style='font-weight: 600; margin-top: 0.5rem;'>Research Complete!</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style='background: #f3f4f6; padding: 1.5rem; border-radius: 10px; text-align: center;'>
                <div style='font-size: 3rem;'>⏳</div>
                <div style='font-weight: 600; margin-top: 0.5rem; color: #6b7280;'>Ready to Research</div>
            </div>
            """, unsafe_allow_html=True)

    if st.session_state.research_completed and not st.session_state.research_error:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("---")
        st.markdown("## 📄 Research Results")
        output_files = {
            "reports/research_findings.md": ("🔍", "Research Findings", "Raw research data and sources"),
            "reports/analysis_report.md": ("📊", "Analysis Report", "Key insights and patterns"),
            "reports/final_report.md": ("📝", "Final Report", "Comprehensive summary"),
            "reports/qa_report.md": ("🎯", "Quality Assurance", "Final review and approval"),
        }
        tab_labels = [f"{icon} {title}" for _, (icon, title, _) in output_files.items()]
        tabs = st.tabs(tab_labels)
        for i, (filename, (icon, title, desc)) in enumerate(output_files.items()):
            with tabs[i]:
                st.markdown(f"**{desc}**")
                st.markdown("<br>", unsafe_allow_html=True)
                if os.path.exists(filename):
                    with open(filename, 'r', encoding='utf-8') as f:
                        content = f.read()
                    with st.container():
                        st.markdown(content)
                    col1, col2, col3 = st.columns([1, 2, 1])
                    with col2:
                        st.download_button(
                            label=f"📥 Download {title}",
                            data=content,
                            file_name=os.path.basename(filename),
                            mime="text/markdown",
                            key=f"download_{filename}",
                            use_container_width=True
                        )
                else:
                    st.warning(f"⚠️ File {filename} not found")


def render_footer():
    """Render footer"""
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; color: white;'>
        <p style='font-size: 1.1rem; margin: 0;'><strong>Built with  CrewAI, Streamlit & NVIDIA NIM</strong></p>
        <p style='margin: 0.5rem 0 0 0; opacity: 0.9;'>Be specific with your research topics</p>
    </div>
    """, unsafe_allow_html=True)


def main():
    render_header()
    render_sidebar()
    render_main_content()
    render_footer()


if __name__ == "__main__":
    main()
