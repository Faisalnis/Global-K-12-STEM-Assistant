# 🌍 Global K-12 STEM Assistant

An AI-powered multi-agent assistant designed to support educators, parents, and students worldwide in STEM education. The assistant generates tailored curricula, interactive lesson plans, hands-on robotics/maker projects, assessments, STEM career guidance, and parent reports in multiple languages.

---

## 🏛️ System Architecture & Workflow

The Global K-12 STEM Assistant uses an orchestrator-agent architecture combined with a **Retrieval-Augmented Generation (RAG)** system using **ChromaDB**. 

Here is the system architecture and agentic workflow of the application:

![AI Agentic Architecture Workflow](architecture%20diagram.png)

### 👥 Meet the Collaborative AI Agents

1. **Curriculum Alignment Agent (RAG)**: Integrates with the ChromaDB vector store. It retrieves local curriculum standards matching the target grade level, subject, and topic (e.g., NGSS, CSTA, Common Core) and provides the formal base standards.
2. **Lesson Planner Agent**: Uses the retrieved standards to scaffold a complete **5E inquiry-based lesson sequence** (Engage, Explore, Explain, Elaborate, Evaluate) tailored to the grade level and constraints.
3. **Robotics & Maker Agent**: Generates custom building guides, hardware schematics, and functional code samples (Arduino C++, MicroPython, or block pseudo-code) based on the target topic and hardware constraints.
4. **Assessment Agent**: Produces diagnostic tests, multiple-choice quizzes, formative exit tickets, and a detailed standards-based evaluation rubric table.
5. **STEM Careers Agent**: Maps the lesson constructs to modern industry occupations (e.g., Robotics Specialist, Green Energy Consultant), outlining required skills, median salary ranges, and spotlighting diverse historical/current STEM role models.
6. **Parent Report Agent**: Translates a simplified home correspondence summary letter and discussion starters into the selected community language (English, Spanish, French, Arabic, Chinese, Portuguese, Hindi, etc.) to foster at-home learning.

---

## 🖥️ Streamlit Dashboard UI

The system features an adaptive, dark-themed dashboard built in Streamlit using customized typography and glassmorphism styling. 

![Streamlit UI Dashboard](app%20screen.png)

---

## 📁 Project Structure

```text
├── agents/             # Collaborative AI agent classes and behaviors
│   ├── orchestrator_agent.py
│   ├── curriculum_agent.py
│   ├── lesson_planner_agent.py
│   ├── robotics_agent.py
│   ├── assessment_agent.py
│   ├── career_agent.py
│   └── parent_report_agent.py
├── rag/                # RAG workflow (embeddings, retrievers, vector stores)
│   ├── vector_store.py
│   ├── embeddings.py
│   ├── retriever.py
│   └── ingest_data.py  # Ingests initial STEM standards into ChromaDB
├── datasets/           # Datasets, STEM standards, CSV databases
│   └── chroma_db/      # Persisted ChromaDB local database
├── prompts/            # Managed text prompts for specialized agents
├── app/                # Streamlit UI application code
│   ├── config.py
│   ├── main.py
│   └── streamlit_app.py
├── tests/              # Unit and integration tests
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

---

## 🚀 Setup & Installation

### 1. Prerequisites
Ensure you have **Python 3.9** or higher installed.

### 2. Clone and Setup Environment
Clone the repository, create a virtual environment, and install dependencies:

```bash
# Clone the repository
git clone <your-repository-url>
cd <repository-folder>

# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Populate Vector Database (RAG)
Before running the app, populate the ChromaDB vector database with the curricular standards:
```bash
python rag/ingest_data.py
```

### 4. Configure API Keys (Optional)
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_google_gemini_api_key_here
```
> [!NOTE]
> If no API key is specified, the application will run in **Offline Mock Fallback Mode**. The client will automatically generate realistic, fully-structured educational content matching your selections so you can test all agent workflows without calling the live Gemini API.

### 5. Run the Application
Start the Streamlit application:
```bash
streamlit run app/streamlit_app.py
```
Or run the python launcher:
```bash
python app/main.py
```
The application will open in your default browser at `http://localhost:8501`.

