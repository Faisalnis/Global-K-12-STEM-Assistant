# Global K-12 STEM Assistant

An AI-powered assistant designed to support educators, parents, and students worldwide in STEM education. The assistant generates tailored curricula, interactive lesson plans, hands-on robotics/maker projects, assessments, STEM career guidance, and parent reports in multiple languages.

## Project Structure

This project follows a clean, modular structure for scaling AI agents, RAG (Retrieval-Augmented Generation), datasets, and prompts:

```text
├── agents/            # AI Agent definitions and behaviors
├── rag/               # Retrieval-Augmented Generation workflows and vector stores
├── datasets/          # Curated STEM standards, curriculum alignments, and datasets
├── prompts/           # Managed prompt templates for LLMs
├── models/            # Local model configurations or model wrappers
├── outputs/           # Cache or storage for generated lessons and reports
├── docs/              # System documentation and guides
├── tests/             # Unit and integration tests
├── app/
│   ├── config.py      # App configurations and constants
│   ├── main.py        # Project entry point / runner
│   └── streamlit_app.py # Streamlit UI implementation
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation
```

## Setup & Installation

1. **Prerequisites**: Ensure Python 3.9+ is installed on your system.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the Streamlit Application**:
   ```bash
   streamlit run app/streamlit_app.py
   ```

## Features Scaffolding

- **Sidebar Inputs**: Configure Grade, Subject, Topic, and Language.
- **AI Core Scaffold**: Main input console to interact with the assistant.
- **Output Tabs**:
  - **Curriculum**: Standards alignment (NGSS, IB, etc.) and sequencing.
  - **Lesson Plan**: Detailed educators' guides, step-by-step instructions.
  - **Robotics & Hands-on**: Direct instructions for makerspaces, micro:bit, Arduino, or low-cost materials.
  - **Assessment**: Interactive quizzes, rubrics, and project-based evaluations.
  - **Careers**: Real-world career connections and role models.
  - **Parent Report**: Simplified take-home summaries in the target language.
