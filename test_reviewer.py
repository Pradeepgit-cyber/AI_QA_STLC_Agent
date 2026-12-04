
from crewai import Agent, Task
from requirement_analyst import llm

# Create Test Reviewer Agent
test_reviewer = Agent(
    role="Senior QA Test Reviewer",
    goal="Review test cases for requirement coverage, correctness, completeness and quality.",
    backstory="You are an experienced QA Lead. You carefully review test cases, identify missing scenarios, duplicate cases, incorrect expected results and unsupported assumptions. Never invent business rules.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)


# Create a function to generate Test Review Task
def create_test_review_task(user_requirement, generated_test_cases):

    test_review_task = Task(
        description=f"""
        Review the generated test cases.

        ORIGINAL REQUIREMENT:
        {user_requirement}

        GENERATED TEST CASES:
        {generated_test_cases}

        Review the test cases for:

        1. Requirement coverage
        2. Missing test scenarios
        3. Incorrect or duplicate test cases
        4. Test steps and expected result correctness
        5. Unsupported assumptions

        Provide:
        - Overall review status
        - Test cases that passed review
        - Issues identified
        - Missing test scenarios
        - Recommendations for improvement

        Do not invent business rules.
        """,
        expected_output="""
        A structured QA Test Review Report containing review status,
        passed test cases, identified issues, missing scenarios
        and recommendations.
        """,
        agent=test_reviewer
    )

    return test_review_task
