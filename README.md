# Mentora – Multi-Agent AI Research & Reporting System

Mentora is an AI-powered research assistant designed to automate web research, extract relevant information, and generate structured research reports using a multi-agent architecture.

It combines specialized AI agents for web searching, content extraction, report generation, and critical evaluation to transform raw web information into meaningful, well-organized insights.

## Live Demo

**[Launch Mentora](https://mentora-cf8tdgcgl3foqdmnk8cfju.streamlit.app/)**

Experience the live application directly in your browser.

## Features

- **Automated Web Research:** Searches the web for relevant information based on user-provided topics.
- **Content Extraction:** Extracts useful information from selected web pages using intelligent scraping.
- **Multi-Agent Architecture:** Uses specialized AI agents to manage different stages of the research process.
- **AI-Powered Report Generation:** Generates structured, informative, and comprehensive research reports.
- **Critical Evaluation:** Reviews generated reports for quality, relevance, and completeness.
- **Interactive Dashboard:** Provides a clean Streamlit interface to initiate research and view results.
- **Downloadable Reports:** Allows users to download generated reports in Markdown format.
- **Source References:** Includes references to support the generated research.

## How It Works

Mentora follows a four-stage automated research pipeline:

| Stage | Description |
|---|---|
| 1. Web Search | Finds relevant websites and information using Tavily. |
| 2. Content Extraction | Extracts useful information from selected web pages. |
| 3. Report Generation | Generates a structured report using an AI language model. |
| 4. Critical Review | Evaluates the generated report to improve its quality and completeness. |

## Project Architecture

```text
Mentora/
│
├── ui/
│   ├── app.py
│   └── ...
│
├── agents.py
├── tools.py
├── pipeline.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Tech Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| AI Models | Google Gemini |
| Agent Framework | LangChain |
| Web Search | Tavily API |
| Web Scraping | BeautifulSoup |
| Environment Management | Python Virtual Environment |
| Version Control | Git & GitHub |

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/sujaltyagi01/Mentora.git
cd Mentora
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```powershell
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory and add your API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Replace the placeholders with your actual API keys.

### 5. Run the Application

```bash
streamlit run ui/app.py
```

Open the local URL provided by Streamlit in your browser.

## Environment Variables

| Variable | Purpose |
|---|---|
| `GEMINI_API_KEY` | Provides access to Google Gemini models. |
| `TAVILY_API_KEY` | Provides access to Tavily web search. |

## Project Objective

The primary objective of Mentora is to simplify research by combining web search, information extraction, and AI-driven reasoning into a single automated workflow.

Instead of manually browsing multiple websites and organizing information, users can provide a research topic and let specialized AI agents handle the process of gathering, analyzing, and presenting information.

## Future Enhancements

- Improved multi-agent collaboration and task orchestration.
- More reliable source verification and fact-checking.
- Support for PDF and document-based research.
- Advanced report customization and export formats.
- Research history and saved reports.
- Improved agent performance and reduced execution time.

## Author

**Sujal Tyagi**

B.Tech – Computer Science & Engineering (Data Science)

- GitHub: [@sujaltyagi01](https://github.com/sujaltyagi01)

---

If you find Mentora interesting, consider giving this repository a star.
