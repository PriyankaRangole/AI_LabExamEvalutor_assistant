# 🤖 AI Lab Evaluation Assistant

An AI-powered automated laboratory exam evaluation system built using **Python**, **LangGraph**, and **Groq LLM**. The application evaluates student programming assignments by comparing them with faculty solutions and generates detailed evaluation reports based on a configurable marking scheme.

---

## 🚀 Features

- 📄 Reads Question Paper (PDF/Text)
- 📦 Accepts Faculty & Student ZIP submissions
- 📂 Extracts and analyzes source code
- 🧠 AI-based Question Analysis
- 🔍 AI-based Code Analysis
- ⚖️ Intelligent Evaluation using Faculty Solution
- 📊 Automatic Marks Calculation
- 📝 Markdown Report Generation
- 🔄 Modular LangGraph Workflow
- ⚙️ Configurable Marking Scheme

---

## 🏗️ Project Structure

```text
AI_LabEvaluationAssistant/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
│
├── agents/
│   ├── question_analyzer_agent.py
│   ├── code_analyzer_agent.py
│   ├── prompt_builder_agent.py
│   ├── evaluation_agent.py
│   ├── mark_calculator_agent.py
│   └── markdown_report_agent.py
│
├── graph/
│   ├── workflow.py
│   └── state.py
│
├── services/
│   ├── llm_service.py
│   ├── pdf_service.py
│   ├── zip_service.py
│   ├── source_reader.py
│   └── report_service.py
│
├── utils/
│   ├── banner.py
│   ├── file_picker.py
│   └── json_parser.py
│
├── reports/
├── extracted/
└── markingscheme.json
```

---

## ⚙️ Technologies Used

- Python 3.11+
- LangGraph
- LangChain
- Groq API
- PyPDF
- python-dotenv
- Tkinter

---

## 📋 Prerequisites

- Python 3.11 or later
- Groq API Key

Generate a free API key from:

https://console.groq.com/keys

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/<your-username>/AI_LabEvaluationAssistant.git
```

Navigate to the project

```bash
cd AI_LabEvaluationAssistant
```

Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

Example:

```env
GROQ_API_KEY=your_api_key

MODEL_NAME=llama-3.3-70b-versatile

TEMPERATURE=0

REPORT_FOLDER=reports

EXTRACT_FOLDER=extracted

MARKING_SCHEMA=markingscheme.json

question_paper_path=question_paper.pdf

QUESTION_EXTENSIONS=.pdf,.txt

SOURCE_EXTENSIONS=.py,.java,.cpp,.c,.cs

ZIP_EXTENSION=.zip
```

---

## ▶️ Running the Application

```bash
python app.py
```

The application will:

1. Load the question paper
2. Ask for Faculty ZIP
3. Ask for Student ZIP
4. Analyze the question
5. Analyze both source codes
6. Evaluate implementation
7. Calculate marks
8. Generate Markdown report

---

## 🔄 Workflow

```text
Question Paper
      │
      ▼
Question Analyzer Agent
      │
      ▼
Code Analyzer Agent
      │
      ▼
Prompt Builder Agent
      │
      ▼
Evaluation Agent
      │
      ▼
Marks Calculator Agent
      │
      ▼
Markdown Report Generator
      │
      ▼
Evaluation Report
```

---

## 📊 Generated Report

The generated report contains:

- Student Information
- Marks Obtained
- Criterion-wise Evaluation
- Completion Percentage
- Missing Features
- Matched Features
- Overall Feedback

Reports are stored inside:

```
reports/
```

---

## 📂 Supported Files

### Question Paper

- PDF
- TXT
- Markdown

### Source Code

- Python
- Java
- C
- C++
- C#
- JavaScript
- TypeScript
- Go
- PHP
- SQL
- Kotlin
- Swift
- Scala
- Rust
- HTML/CSS/XML

---

## 🧩 Architecture

```text
                 app.py
                    │
                    ▼
             LangGraph Workflow
                    │
     ┌──────────────┴──────────────┐
     ▼                             ▼
 AI Agents                     Services
     │                             │
     ▼                             ▼
 Utilities                 Groq LLM / File Processing
```

---

## 🎯 Future Enhancements

- PDF Report Generation
- Excel Marksheet Export
- Plagiarism Detection
- Unit Test Evaluation
- Code Compilation
- Syntax Error Detection
- Multi-Student Batch Evaluation
- Web Interface using Streamlit or FastAPI
- Database Integration
- LMS Integration

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Priyanka**

Software Engineer | AI & Python Developer

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.