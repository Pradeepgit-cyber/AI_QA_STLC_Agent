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
- **Automation Code Generator:** Generates Selenium Python automation code from multiple test cases stored in a file.
- **Selenium + Pytest:** Executes AI-generated automated tests on the SauceDemo website.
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
├── approved_test_cases.txt
├── architecture_diagram.md
├── generated_test_cases.txt
├── requirement_analysis_report.txt
├── test_review_report.txt
├── requirements.txt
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
pip install -r requirements.txt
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

### Step 3: Prepare approved test cases

Add the selected test cases to:

```text
approved_test_cases.txt
```

Review the test cases before using them for automation code generation.

### Step 4: Generate Selenium automation code

```bash
python automation_code_generator.py
```

The AI Automation Code Generator reads the test cases from `approved_test_cases.txt` and generates Selenium Pytest code.

Generated code is saved at:

```text
generated_automation/generated_test.py
```

Review the generated code before execution.

### Step 5: Execute AI-generated automation tests

```bash
pytest -v -s generated_automation/generated_test.py
```

### Step 6: Generate HTML execution report

```bash
pytest -v -s generated_automation/generated_test.py --html=reports/ai_generated_automation_report.html --self-contained-html
```

Open the report on macOS:

```bash
open reports/ai_generated_automation_report.html
```

### Step 7: Execute the separately written SauceDemo test suite

```bash
pytest -v -s test_saucedemo.py
```

Generate its HTML report:

```bash
pytest -v -s test_saucedemo.py --html=reports/qa_execution_report.html --self-contained-html
```

## Sample Results

### DeepEval Evaluation

| Metric | Result |
|---|---:|
| Quality Score | 1.00 |
| Threshold | 0.70 |
| Evaluation Status | PASS |
| Pass Rate | 100% |

Note: The DeepEval score reflects the configured evaluation criteria. It does not guarantee complete requirement coverage or correctness of every test case. QA review and validation remain necessary.

### Selenium Automation Execution

**AI-generated automation tests:**

| Test Case | Result |
|---|---|
| TC_POS_001 – Add product to cart | PASS |
| TC_POS_003 – Proceed to checkout | PASS |
| TC_BE_001 – Checkout with exactly one product | PASS |

**Final execution result: 3 passed, 0 failed.**

HTML execution report generated successfully:

`reports/ai_generated_automation_report.html`

**Additional SauceDemo test suite:** 4 tests passed in the earlier execution.

## Important Project Limitations

- The automation code generator uses the selected test cases supplied in `approved_test_cases.txt`; test-case selection is not fully autonomous.
- AI-generated automation code should be reviewed before execution.
- SauceDemo is a demo application and does not support every business rule in the original sample requirement, such as quantity updates.
- The DeepEval score is limited to the configured evaluation criteria.

## Future Enhancements

- Integrate automated test-case selection with the test review agent.
- Improve automation code validation and self-healing capabilities.
- Add Page Object Model (POM) architecture.
- Expand test coverage for additional application workflows.
- Integrate with CI/CD pipelines.

## Author

**Pradeep Baraik**

AI-Powered QA STLC Agent – A practical demonstration of Agentic AI and AI-assisted software testing.

GitHub Repository: https://github.com/Pradeepgit-cyber/AI_QA_STLC_Agent
