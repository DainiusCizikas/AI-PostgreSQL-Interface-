import os
from google.genai import Client
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = Client(api_key=api_key)

def get_sql_from_ai(user_query):
    model = "gemini-3.1-flash-lite"

    config = types.GenerateContentConfig(system_instruction = """
    You are an FP&A SQL Assistant. 
    The database has a table named 'financial_actuals' with these columns:
    - date (DATE)
    - department (TEXT)
    - category (TEXT)
    - amount (DECIMAL)
    - description (TEXT)

    Respond ONLY with the SQL query. Do not use markdown blocks or explain yourself.
    """)

    try:
        response = client.models.generate_content(
            model=model,
            config=config,
            contents=user_query)
        return response.text.strip()
    except Exception as e:
        if "429" in str(e):
            return "Credit limit reached"
        return f"Error: {e}"