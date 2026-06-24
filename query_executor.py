from sqlalchemy import create_engine
import pandas as pd
import os
from dotenv import load_dotenv
from ai_engine import get_sql_from_ai

load_dotenv()

def run_query(query):
    DB_URL = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@localhost:5432/{os.getenv('DB_NAME')}"
    engine = create_engine(DB_URL)

    try:
        result_df = pd.read_sql(query, engine)
        return result_df
    except Exception as e:
        return f"Error executing query: {e}"

def execute_query(user_query):

    sql_query = get_sql_from_ai(user_query)

    result_of_query = run_query(sql_query)

    return result_of_query