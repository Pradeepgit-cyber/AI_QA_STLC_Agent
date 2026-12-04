
import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM

# Step 1: Load Gemini API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Step 2: Configure Gemini
llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=api_key,
    temperature=0.1
)

# Step 3: Create Automation Code Generator Agent
automation_agent = Agent(
    role="Senior Selenium Automation Engineer",

    goal="Convert approved manual test cases into executable Selenium Python automation scripts.",

    backstory="""
    You are an experienced Selenium Automation Engineer.

    You write clean Python automation scripts using:
    - Selenium WebDriver
    - Pytest
    - Explicit waits
    - Page element locators

    Never invent application functionality.
    Generate code only for the supplied test case.
    """,

    llm=llm,
    verbose=True,
    allow_delegation=False
)


# Step 4: Read test case
test_case = input("\nEnter the approved test case:\n")

if not test_case.strip():
    raise ValueError("Test case cannot be empty!")


# Step 5: Create code generation task
automation_task = Task(


description=f"""
Convert the approved manual test case into a COMPLETE
executable Selenium Python Pytest automation script.

TEST CASE:
{test_case}

Application URL:
https://www.saucedemo.com/

Demo credentials:
Username: standard_user
Password: secret_sauce

IMPORTANT INSTRUCTIONS:

1. Read every test step in the supplied test case carefully.
2. Implement ALL test steps in the same order.
3. Do not generate only a login test unless the supplied
   test case is specifically about login.
4. For TC_POS_001, perform these actions:
   - Open SauceDemo.
   - Login with valid credentials.
   - Wait until the inventory page is visible.
   - Locate Sauce Labs Backpack.
   - Click its Add to cart button.
   - Open the shopping cart.
   - Verify Sauce Labs Backpack is displayed.
5. Use Selenium WebDriver and Pytest.
6. Use explicit waits instead of time.sleep().
7. Include meaningful assertions.
8. Use try-finally to close the browser.
9. Do not skip any test step.
10. Do not invent unsupported functionality.

Return only complete executable Python code.
""",


    expected_output="""
    A complete executable Python Selenium Pytest test script.
    """,

    agent=automation_agent
)


# Step 6: Execute AI Agent
crew = Crew(
    agents=[automation_agent],
    tasks=[automation_task],
    verbose=True
)

result = crew.kickoff()


# Step 7: Save generated automation code
generated_code = result.raw

os.makedirs("generated_automation", exist_ok=True)

file_path = "generated_automation/generated_test.py"

with open(file_path, "w", encoding="utf-8") as file:
    file.write(generated_code)

print("\n========== CODE GENERATION COMPLETED ==========")
print(f"Generated code saved at: {file_path}")
