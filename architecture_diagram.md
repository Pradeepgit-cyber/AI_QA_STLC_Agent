```mermaid
flowchart TD
    A["Software Requirement"] --> B["Requirement Analyst Agent"]
    B --> C["Requirement Analysis Report"]
    C --> D["Test Designer Agent"]
    D --> E["Generated Test Cases"]
    E --> F["Test Reviewer Agent"]
    F --> G["Test Review Report"]

    G --> H["Approved Test Case"]
    H --> I["Automation Code Generator"]
    I --> J["Generated Selenium Python Code"]
    J --> K["Pytest Execution"]
    K --> L["SauceDemo Website"]
    K --> M["HTML Execution Report"]

    A --> N["DeepEval Evaluation"]
    E --> N
    G --> N
    N --> O["Quality Score and PASS/FAIL"]
    O --> P["Evaluation Report"]

    Q["Gemini 3.5 Flash Lite"] -.-> B
    Q -.-> D
    Q -.-> F
    Q -.-> I
    Q -.-> N
```