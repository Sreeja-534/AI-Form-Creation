
import os
import json

from google import genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")

if not API_KEY:
    raise ValueError("Gemini API key missing in .env")

client = genai.Client(api_key=API_KEY)


def ask_gemini(prompt):

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)


def identify_employee(user_query, employee_ids, columns):

    prompt = f"""
    You identify employees from a company database.

    User request: {user_query}

    Available employee IDs: {employee_ids}
    Available columns: {columns}

    Identify the exact employee requested.

    Return JSON:
    {{
        "employee_id": "EMP102"
    }}

    If the employee cannot be identified, return null.
    Never invent an employee ID.
    """

    result = ask_gemini(prompt)

    return result.get("employee_id")


def map_form_fields(placeholders, excel_columns):

    prompt = f"""
    Match document form fields with Excel columns.

    Form fields: {placeholders}

    Excel columns: {excel_columns}

    Return a JSON object where:
    - Each key is an exact form field name.
    - Each value is an exact Excel column name.
    - Use null if no suitable column exists.

    Example:
    {{
        "employee_name": "Name",
        "department": "Department"
    }}

    Do not invent field names or column names.
    """

    return ask_gemini(prompt)
