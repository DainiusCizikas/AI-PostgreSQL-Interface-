import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def upload_csv_to_sql(file_path):
    try:
        engine = create_engine(DB_URL)

        df = pd.read_csv(file_path)

        df.to_sql('financial_actuals', engine, if_exists='replace', index=False)

        print("Successfully uploaded data to PostgreSQL!")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    upload_csv_to_sql('financial_actuals.csv')