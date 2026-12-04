

from datetime import datetime
from crewai import Crew, Process

# Import all three agents and their task functions
from requirement_analyst import (
    requirement_analyst,
    create_requirement_task
)

from test_designer import (
    test_designer,
    create_test_design_task
)

from test_reviewer import (
    test_reviewer,
    create_test_review_task
)


# Get software requirement from user
user_requirement = input("\nEnter your software requirement:\n")

if not user_requirement.strip():
    raise ValueError("Requirement cannot be empty!")


# STEP 1: Create Requirement Analysis Task
requirement_task = create_requirement_task(user_requirement)


# STEP 2: Create Test Design Task
test_design_task = create_test_design_task(
    user_requirement,
    "Use the Requirement Analysis output provided in the task context."
)

# Pass Requirement Analysis output to Test Designer
test_design_task.context = [requirement_task]


# STEP 3: Create Test Review Task
test_review_task = create_test_review_task(
    user_requirement,
    "Use the generated test cases provided in the task context."
)

# Pass Requirement Analysis and Test Design outputs to Reviewer
test_review_task.context = [requirement_task, test_design_task]


# Create one common Crew with all three agents
qa_crew = Crew(
    agents=[
        requirement_analyst,
        test_designer,
        test_reviewer
    ],
    tasks=[
        requirement_task,
        test_design_task,
        test_review_task
    ],
    process=Process.sequential,
    verbose=True
)


# Execute all three agents
print("\n========== STARTING AI QA WORKFLOW ==========\n")

result = qa_crew.kickoff()


# Get individual agent outputs
requirement_result = requirement_task.output.raw
test_design_result = test_design_task.output.raw
review_result = test_review_task.output.raw


# Generate timestamp
current_datetime = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")


# Save Requirement Analysis Report
with open("requirement_analysis_report.txt", "w", encoding="utf-8") as file:
    file.write("AI QA AGENT - REQUIREMENT ANALYSIS REPORT\n")
    file.write(f"Generated Date & Time: {current_datetime}\n\n")
    file.write(str(requirement_result))


# Save Test Case Report
with open("generated_test_cases.txt", "w", encoding="utf-8") as file:
    file.write("AI QA AGENT - TEST CASE REPORT\n")
    file.write(f"Generated Date & Time: {current_datetime}\n\n")
    file.write(str(test_design_result))


# Save Test Review Report
with open("test_review_report.txt", "w", encoding="utf-8") as file:
    file.write("AI QA AGENT - TEST REVIEW REPORT\n")
    file.write(f"Reviewed Date & Time: {current_datetime}\n\n")
    file.write(str(review_result))


# Display final summary
print("\n========== AI QA WORKFLOW COMPLETED ==========")
print(f"Generated Date & Time: {current_datetime}")

print("\nAll three agents executed successfully!")
print("\nReports saved:")
print("1. requirement_analysis_report.txt")
print("2. generated_test_cases.txt")
print("3. test_review_report.txt")
