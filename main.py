import os
import json
import re
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Initialize Groq Client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
DATA_FOLDER = "data"


def read_file(file_path):
    """Read text file content."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return ""


def extract_claim_data(text):
    """
    Extract FNOL fields using Groq LLM.
    """
    prompt = f"""
You are an insurance assistant.

Extract the following fields from the text below.
Return ONLY valid JSON. Do not include any text before or after the JSON.

{{
  "policyNumber": "",
  "policyholderName": "",
  "date": "",
  "time": "",
  "location": "",
  "description": "",
  "claimType": "",
  "estimatedDamage": 0
}}

Claim Text:
{text}
"""

    try:
        response = client.chat.completions.create(
            # UPDATED MODEL NAME to a currently supported one
            model="llama-3.1-8b-instant", 
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            response_format={"type": "json_object"} # Enforces JSON output
        )
        
        content = response.choices[0].message.content
        return json.loads(content)

    except Exception as e:
        print("Groq extraction failed:", e)
        return {}


def determine_route(data):
    """Apply routing rules."""
    # Safely get description and convert to lowercase
    desc = (data.get("description") or "").lower()

    # 1. Investigation Flag
    if "fraud" in desc or "staged" in desc or "inconsistent" in desc:
        return "Investigation Flag", "Suspicious keywords found in description."

    # 2. Mandatory Fields Check
    # Note: We treat 0 as valid for damage, but check for empty strings/None for others
    mandatory = ["policyNumber", "policyholderName", "date", "claimType"]
    missing = []
    
    for field in mandatory:
        val = data.get(field)
        if not val: # Checks for None, empty string, etc.
            missing.append(field)
            
    if missing:
        return "Manual Review", f"Missing mandatory fields: {missing}"

    # 3. Specialist Queue
    if data.get("claimType") == "injury":
        return "Specialist Queue", "Injury-related claim."

    # 4. Fast-track Logic
    # Ensure damage is treated as a number
    damage = data.get("estimatedDamage", 0)
    try:
        damage = float(damage)
    except (ValueError, TypeError):
        damage = 0

    if damage < 25000:
        return "Fast-track", "Low estimated damage."

    return "Standard Review", "Standard processing."


def main():
    # Check if data folder exists
    if not os.path.exists(DATA_FOLDER):
        print(f"Error: The folder '{DATA_FOLDER}' does not exist.")
        return

    files = os.listdir(DATA_FOLDER)
    if not files:
        print(f"No files found in '{DATA_FOLDER}' folder.")
        return

    for file in files:
        # Only process text files
        if not file.endswith(".txt"):
            continue
            
        print(f"\nProcessing {file}")
        text = read_file(os.path.join(DATA_FOLDER, file))
        
        if not text:
            print("Skipping empty file.")
            continue

        extracted = extract_claim_data(text)
        route, reason = determine_route(extracted)

        # Identify specific missing fields for the output
        missing_in_output = [k for k, v in extracted.items() if not v]

        output = {
            "extractedFields": extracted,
            "missingFields": missing_in_output,
            "recommendedRoute": route,
            "reasoning": reason
        }

        print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()