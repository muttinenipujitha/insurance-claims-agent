🧠 Autonomous Insurance Claims Processing Agent
===============================================

A lightweight Python agent that automates the intake of **First Notice of Loss (FNOL)** documents.The agent extracts key information from unstructured text, validates it against business rules, and routes insurance claims to the appropriate workflow with clear, explainable reasoning.

This project is intentionally kept **simple, readable, and maintainable**, aligning with expectations for a **Junior Developer assignment**.

📑 Table of Contents
--------------------

*   Features
    
*   Installation
    
*   Usage
    
*   Routing Logic
    
*   Sample Output
    
*   Project Structure
    
*   Tech Stack
    
*   Design Notes
    
*   Final Notes
    

✨ Features
----------

*   **AI-Powered Extraction**
    
    *   Uses Groq-hosted **LLaMA 3.1 (8B)** to convert unstructured FNOL text into structured JSON.
        
*   **Rule-Based Routing**
    
    *   Automatically routes claims to predefined workflows.
        
*   **Data Validation**
    
    *   Detects missing mandatory fields to prevent incomplete claim processing.
        
*   **Explainable Decisions**
    
    *   Every routing decision includes a clear, human-readable explanation.
        

🛠 Installation
---------------

### 1\. Clone the repository

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   git clone   cd insurance-claims-agent   `

### 2\. Install dependencies

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   pip install -r requirements.txt   `

### 3\. Set up environment variables

Create a .env file in the project root:

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   GROQ_API_KEY=gsk_your_api_key_here   `

⚠️ **Do not commit .env to version control**

▶️ Usage
--------

1.  Place FNOL text files inside the data/ directory.
    
2.  Run the agent:
    

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   python main.py   `

The agent processes each file and prints a structured JSON result to the console.

🔀 Routing Logic
----------------

The agent applies the following rule hierarchy (top-down):

### 🚩 Investigation Flag

Triggered if the description contains keywords such as:

*   fraud
    
*   staged
    
*   inconsistent
    

### 👀 Manual Review

Triggered if **any mandatory field is missing**:

*   Policy Number
    
*   Policyholder Name
    
*   Date
    
*   Claim Type
    

### 🧑‍⚕️ Specialist Queue

Triggered if:

*   claimType is "injury"
    

### ⚡ Fast-track

Triggered if:

*   All mandatory fields are present
    
*   estimatedDamage < £25,000
    

### 📋 Standard Review

Default fallback when none of the above conditions apply.

📦 Sample Output
----------------

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   {    "extractedFields": {      "policyNumber": "POL1001",      "policyholderName": "John Smith",      "date": "2025-01-10",      "time": "10:30 AM",      "location": "London",      "description": "Minor rear-end collision.",      "claimType": "property",      "estimatedDamage": 12000    },    "missingFields": [],    "recommendedRoute": "Fast-track",    "reasoning": "Low estimated damage."  }   `

📁 Project Structure
--------------------

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   insurance-claims-agent/  ├── main.py               # Main application logic  ├── requirements.txt      # Python dependencies  ├── .env                  # API keys (excluded from git)  ├── .gitignore            # Git ignore rules  ├── README.md             # Project documentation  └── data/                 # Input FNOL documents      ├── claim_1.txt      ├── claim_2.txt      └── claim_3.txt   `

🧰 Tech Stack
-------------

*   **Language:** Python 3.9+
    
*   **AI Model:** LLaMA 3.1 (8B) via Groq
    
*   **Libraries:**
    
    *   groq
        
    *   python-dotenv
        

🧩 Design Notes
---------------

*   Prioritizes **clarity over complexity**
    
*   Business logic implemented using straightforward, readable functions
    
*   AI integration isolated to the extraction step for easy replacement or mocking
    
*   Avoids over-engineering while remaining extensible
    

✅ Final Notes
-------------

This project demonstrates:

*   Clean Python coding practices
    
*   Logical problem decomposition
    
*   Safe handling of incomplete data
    
*   Practical and responsible AI integration
    

It is designed to be **easy to review, easy to run, and reliable**, making it well-suited for junior-level technical evaluations.