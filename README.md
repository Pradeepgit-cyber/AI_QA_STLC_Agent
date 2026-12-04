# AI-Powered QA STLC Agent

An AI-powered Quality Assurance project that uses **CrewAI, Google Gemini, DeepEval, Selenium, and Pytest** to automate key activities of the Software Testing Life Cycle (STLC).

## Project Overview

This project demonstrates how Generative AI and Agentic AI can assist QA engineers in requirement analysis, test case design, test review, test automation code generation, and test execution.

The workflow uses multiple specialized AI agents to support the QA process and DeepEval to evaluate the quality of AI-generated test cases.

## Key Features

- **Requirement Analysis Agent:** Analyzes software requirements and identifies functionalities, acceptance criteria, ambiguities, and missing information.
- **Test Design Agent:** Generates positive, negative, and boundary test cases.
- **Test Review Agent:** Reviews generated test cases for coverage, correctness, completeness, and unsupported assumptions.
- **DeepEval Evaluation:** Evaluates AI-generated test case quality using a GEval metric.
- **Automation Code Generator:** Generates Selenium Python automation code from an approved test case.
- **Selenium + Pytest:** Executes automated tests on the SauceDemo website.
- **HTML Reports:** Generates execution and evaluation reports.

## Architecture

View the [AI QA STLC Architecture Diagram](architecture_diagram.md) for the complete workflow.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| CrewAI | Agentic AI framework |
| Google Gemini | Large Language Model |
| DeepEval | AI output evaluation |
| Selenium | Browser automation |
| Pytest | Test execution framework |
| pytest-html | HTML execution reports |
| python-dotenv | Environment variable management |

## Project Structure

```text
AI_QA_STLC_Agent/
│
├── main.py
├── requirement_analyst.py
├── test_designer.py
├── test_reviewer.py
├── evaluate_agent.py
├── automation_code_generator.py
├── test_saucedemo.py
├── test_gemini.py
│
├── architecture_diagram.md
├── generated_test_cases.txt
├── requirement_analysis_report.txt
├── test_review_report.txt
│
├── generated_automation/
│   └── generated_test.py
│
├── evaluation_reports/
│
├── reports/
│
├── .env
└── .gitignore
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Pradeepgit-cyber/AI_QA_STLC_Agent.git
cd AI_QA_STLC_Agent
```

### 2. Create a virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install crewai google-genai python-dotenv deepeval selenium pytest pytest-html
```

### 4. Configure Gemini API Key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Do not upload your `.env` file or expose your API key publicly.

### 5. Configure DeepEval

Set your Gemini model:

```bash
deepeval set-gemini --model=gemini-3.5-flash-lite
```

## How to Execute

### Step 1: Run the AI QA STLC workflow

```bash
python main.py
```

This generates requirement analysis, test cases, and test review reports.

### Step 2: Evaluate generated test cases

```bash
python evaluate_agent.py
```

DeepEval evaluates the generated test cases and saves a timestamped evaluation report.

### Step 3: Generate Selenium automation code

```bash
python automation_code_generator.py
```

Enter an approved test case when prompted. Review the generated code before execution.

### Step 4: Execute