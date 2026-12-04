
import os
from dotenv import load_dotenv
from crewai import Agent, Task, LLM

# Load Gemini API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Configure Gemini LLM
llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=api_key,
    temperature=0.2
)

# Create Requirement Analyst Agent
requirement_analyst = Agent(
    role="Senior QA Requirement Analyst",
    goal="Analyze software requirements and identify functionalities, acceptance criteria, ambiguities and missing information.",
    backstory="You are an experienced Manual QA Engineer. You analyze requirements carefully. Never invent missing business rules. Clearly separate assumptions from confirmed requirements.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Create a function to generate Requirement Analysis Task
def create_requirement_task(user_requirement):

    requirement_task = Task(
        description=f"""
        Analyze the following software requirement:

        {user_requirement}

        Identify:
        1. Main functionalities
        2. Acceptance criteria
        3. Missing information
        4. Ambiguities
        5. Assumptions (separately)

        Do not invent any business rules.
        """,
        expected_output="""
        A structured QA requirement analysis report containing
        functionalities, acceptance criteria, missing information,
        ambiguities and separately listed assumptions.
        """,
        agent=requirement_analyst
    )

    return requirement_task
