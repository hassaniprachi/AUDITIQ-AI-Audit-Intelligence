import streamlit as st
import os
import json
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv
from google import genai

from audit_engine import (
    load_data,
    get_summary,
    get_fraud_counts,
    filter_transactions,
    get_employee_analysis,
    get_branch_analysis,
    get_payment_analysis,
    get_transaction_details
)


# --------------------------------------------------
# 1. INITIALIZE GEMINI
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

# First check local .env
API_KEY = os.getenv("GEMINI_API_KEY")

# If not found, check Streamlit Cloud Secrets
if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        API_KEY = None

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Configure GEMINI_API_KEY "
        "in your .env file or Streamlit Secrets."
    )

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

df = load_data()


# --------------------------------------------------
# 3. UNDERSTAND USER QUESTION
# --------------------------------------------------

def understand_question(question):

    prompt = f"""
You are an intent parser for an Audit and Fraud Detection system.

Convert the user's question into JSON instructions.

Supported actions:

1. summary
2. fraud_counts
3. filter
4. employee_analysis
5. branch_analysis
6. payment_analysis
7. transaction_lookup
8. unsupported

Allowed filter fields:

- audit_status: "Review" or "Normal"
- fraud_score: integer from 0 to 3
- employee_id: employee ID such as "E093"
- branch_id: branch ID such as "B004"
- payment_method: payment method name
- transaction_type: transaction type
- high_value: true or false
- suspicious_hour: true or false
- large_refund: true or false
- min_amount: number
- min_refund: number

Rules:

- Never invent employee IDs or branch IDs.
- Only include filters explicitly requested or clearly implied.
- If the user asks for high-value transactions, use high_value=true.
- If the user asks for low-value transactions, use high_value=false.
- "High risk" means Fraud Score >= 2. Use a separate
  filter called min_fraud_score with value 2.
- If the user asks for a specific transaction ID, use
  transaction_lookup.
- If the question is unrelated to this dataset, use unsupported.
- Return JSON only. Do not use Markdown.

Required JSON structure:

{{
  "action": "filter",
  "filters": {{}},
  "transaction_id": null
}}

User question:
{question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    response_text = response.text.strip()

    # Remove Markdown code fences if Gemini adds them
    if response_text.startswith("```"):
        response_text = response_text.replace("```json", "")
        response_text = response_text.replace("```", "").strip()

    return json.loads(response_text)


# --------------------------------------------------
# 4. VALIDATE GEMINI INSTRUCTIONS
# --------------------------------------------------

ALLOWED_ACTIONS = {
    "summary",
    "fraud_counts",
    "filter",
    "employee_analysis",
    "branch_analysis",
    "payment_analysis",
    "transaction_lookup",
    "unsupported"
}

ALLOWED_FILTERS = {
    "audit_status",
    "fraud_score",
    "employee_id",
    "branch_id",
    "payment_method",
    "transaction_type",
    "high_value",
    "suspicious_hour",
    "large_refund",
    "min_amount",
    "min_refund",
    "min_fraud_score"
}


def validate_instructions(instructions):

    action = instructions.get("action")

    if action not in ALLOWED_ACTIONS:
        raise ValueError("Gemini returned an invalid action.")

    filters = instructions.get("filters", {})

    if not isinstance(filters, dict):
        raise ValueError("Invalid filter instructions.")

    unknown_filters = set(filters) - ALLOWED_FILTERS

    if unknown_filters:
        raise ValueError("Unsupported filter detected.")

    if "audit_status" in filters:
        if str(filters["audit_status"]).lower() not in {
            "review", "normal"
        }:
            raise ValueError("Invalid audit status.")

    if "fraud_score" in filters:
        score = int(filters["fraud_score"])
        if score not in range(4):
            raise ValueError("Fraud score must be between 0 and 3.")

    if "min_fraud_score" in filters:
        score = int(filters["min_fraud_score"])
        if score not in range(4):
            raise ValueError("Invalid minimum fraud score.")

    for key in ["high_value", "suspicious_hour", "large_refund"]:
        if key in filters and not isinstance(filters[key], bool):
            raise ValueError(f"{key} must be true or false.")

    for key in ["min_amount", "min_refund"]:
        if key in filters:
            filters[key] = float(filters[key])

    return instructions


# --------------------------------------------------
# 5. EXECUTE THE AUDIT ACTION
# --------------------------------------------------

def execute_action(instructions):

    action = instructions["action"]
    filters = instructions.get("filters", {})

    if action == "summary":
        return get_summary(df)

    if action == "fraud_counts":
        return get_fraud_counts(df)

    if action == "employee_analysis":
        return get_employee_analysis(df).head(10)

    if action == "branch_analysis":
        return get_branch_analysis(df).head(10)

    if action == "payment_analysis":
        return get_payment_analysis(df)

    if action == "transaction_lookup":

        transaction_id = instructions.get("transaction_id")

        if not transaction_id:
            return "Please provide a transaction ID."

        return get_transaction_details(df, transaction_id)

    if action == "filter":

        min_fraud_score = filters.pop("min_fraud_score", None)

        result = filter_transactions(
            df,
            **filters
        )

        if min_fraud_score is not None:
            result = result[
                result["Fraud_Score"] >= min_fraud_score
            ]

        return result

    return "This question is outside the supported audit dataset."


# --------------------------------------------------
# 6. GENERATE AI EXPLANATION
# --------------------------------------------------

def explain_result(question, result):

    if isinstance(result, pd.DataFrame):

        if result.empty:
            evidence = "No matching transactions were found."
        else:
            evidence = f"""
Matching transaction count: {len(result)}

Sample records:
{result.head(10).to_string(index=False)}
"""

    else:
        evidence = str(result)

    prompt = f"""
You are an AI Audit Assistant.

Answer the user's question using ONLY the audit results below.

Rules:
- Do not invent numbers or transaction details.
- Do not claim suspicious transactions are confirmed fraud.
- Explain findings in simple language.
- Mention important counts and patterns.
- If no records match, clearly say so.
- Do not claim that an employee committed fraud based only
  on a high review rate.

User question:
{question}

Actual Python audit results:
{evidence}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# --------------------------------------------------
# 7. MAIN QUESTION-ANSWER FUNCTION
# --------------------------------------------------

def ask_audit_agent(question):

    instructions = understand_question(question)

    instructions = validate_instructions(instructions)

    result = execute_action(instructions)

    explanation = explain_result(question, result)

    return explanation, result


# --------------------------------------------------
# 8. TEST THE AGENT
# --------------------------------------------------

if __name__ == "__main__":

    print("\nAI AUDIT AGENT")
    print("----------------------------")

    while True:

        question = input("\nAsk your audit question: ")

        if question.lower() in ["exit", "quit", "stop"]:
            print("Audit Agent closed.")
            break

        try:
            explanation, result = ask_audit_agent(question)

            print("\nAI AUDIT RESPONSE")
            print("----------------------------")
            print(explanation)

            if isinstance(result, pd.DataFrame):
                print("\nMatching records:", len(result))
                print(result.head(10).to_string(index=False))

            elif isinstance(result, dict):
                print("\nCalculated results:")
                print(json.dumps(result, indent=4))

            elif result is None:
                print("\nNo matching transaction found.")

        except Exception as error:
            print("\nSomething went wrong:", error)
