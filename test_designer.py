
from crewai import Agent, Task
from requirement_analyst import llm
from datetime import datetime

# Create Test Design Agent
test_designer = Agent(
    role="Senior QA Test Design Engineer",
    goal="Create complete and structured test cases based on software requirements.",
    backstory="You are an experienced Manual QA Engineer. You create positive, negative and edge test cases. Never invent missing business rules. Clearly identify assumptions.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)


# Create a function to generate Test Design Task
def create_test_design_task(user_requirement, requirement_analysis):

    test_design_task = Task(
        description=f"""
        Create detailed test cases based on the following requirement
        and requirement analysis.

        ORIGINAL REQUIREMENT:
        {user_requirement}

        REQUIREMENT ANALYSIS:
        {requirement_analysis}

        Generate:
        1. Positive test cases
        2. Negative test cases
        3. Boundary and edge test cases

        For every test case include:
        - Test Case ID
        - Test Scenario
        - Preconditions
        - Test Steps
        - Expected Result

        Do not invent business rules.
        Clearly separate assumptions from confirmed requirements.
        """,
        expected_output="""
        Structured test cases with unique IDs, scenarios,
        preconditions, steps, expected results and a separate
        assumptions section.
        """,
        agent=test_designer
    )

    return test_design_task
