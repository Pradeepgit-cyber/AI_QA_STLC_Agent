
import os
from datetime import datetime
from dotenv import load_dotenv

from deepeval import evaluate
from deepeval.test_case import LLMTestCase, SingleTurnParams
from deepeval.metrics import GEval


# STEP 1: Load Gemini API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file!")

os.environ["GOOGLE_API_KEY"] = api_key


# STEP 2: Get original requirement
requirement = input("\nEnter the original software requirement:\n")

if not requirement.strip():
    raise ValueError("Requirement cannot be empty!")


# STEP 3: Read existing QA Agent reports
def read_report(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()

    return f"Report not found: {filename}"


requirement_analysis = read_report("requirement_analysis_report.txt")
generated_test_cases = read_report("generated_test_cases.txt")
test_review_report = read_report("test_review_report.txt")

if generated_test_cases.startswith("Report not found:"):
    raise FileNotFoundError(
        "generated_test_cases.txt not found. Run main.py first!"
    )


# STEP 4: Configure DeepEval metric
test_case_quality = GEval(
    name="Test Case Quality",
    criteria="""
    Evaluate the generated test cases based on:

    1. Coverage of the original software requirement.
    2. Presence of positive, negative and edge test cases.
    3. Clear test steps and expected results.
    4. Avoidance of unsupported business assumptions.

    Give higher scores for accurate and complete test cases.
    """,
    evaluation_params=[
        SingleTurnParams.INPUT,
        SingleTurnParams.ACTUAL_OUTPUT
    ],
    threshold=0.7
)


# STEP 5: Create evaluation test case
test_case = LLMTestCase(
    input=requirement,
    actual_output=generated_test_cases
)


# STEP 6: Run DeepEval
print("\n========== STARTING DEEPEVAL EVALUATION ==========\n")

evaluation_results = evaluate(
    test_cases=[test_case],
    metrics=[test_case_quality]
)


# STEP 7: Generate timestamp
evaluation_time = datetime.now().astimezone()

timestamp = evaluation_time.strftime(
    "%d-%m-%Y_%I-%M-%S_%p"
)


# STEP 8: Create report folder
report_folder = "evaluation_reports"
os.makedirs(report_folder, exist_ok=True)

report_filename = f"evaluation_report_{timestamp}.txt"
report_path = os.path.join(report_folder, report_filename)


# STEP 9: Save complete QA evaluation report
metric_results = evaluation_results.test_results[0].metrics_data

with open(report_path, "w", encoding="utf-8") as file:

    file.write("AI QA AGENT - COMPLETE EVALUATION REPORT\n")
    file.write("=" * 70 + "\n\n")

    file.write(
        f"Evaluation Date & Time: "
        f"{evaluation_time.strftime('%d-%m-%Y %I:%M:%S %p %Z')}\n\n"
    )

    file.write("1. ORIGINAL SOFTWARE REQUIREMENT\n")
    file.write("-" * 70 + "\n")
    file.write(requirement + "\n\n")

    file.write("2. REQUIREMENT ANALYSIS REPORT\n")
    file.write("-" * 70 + "\n")
    file.write(requirement_analysis + "\n\n")

    file.write("3. GENERATED TEST CASES\n")
    file.write("-" * 70 + "\n")
    file.write(generated_test_cases + "\n\n")

    file.write("4. TEST REVIEW REPORT\n")
    file.write("-" * 70 + "\n")
    file.write(test_review_report + "\n\n")

    file.write("5. DEEPEVAL EVALUATION RESULTS\n")
    file.write("-" * 70 + "\n")

    for metric in metric_results:

        score = metric.score if metric.score is not None else 0
        threshold = metric.threshold
        status = "PASSED" if metric.success else "FAILED"

        file.write(f"Metric Name: {metric.name}\n")
        file.write(f"Quality Score: {score:.2f}\n")
        file.write(f"Threshold: {threshold}\n")
        file.write(f"Evaluation Status: {status}\n")

        if metric.reason:
            file.write(f"Evaluation Reason: {metric.reason}\n")

        file.write("\n")

    file.write("=" * 70 + "\n")
    file.write("END OF EVALUATION REPORT\n")


# STEP 10: Display completion message
print("\n========== EVALUATION COMPLETED ==========")
print("\nComplete QA evaluation report saved successfully!")
print(f"\nReport location: {report_path}")
