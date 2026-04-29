from dotenv import load_dotenv
from ai_engine import get_sql_from_ai
from query_executor import run_query

load_dotenv()

def execute_query():
    print("Type your question about the 'financial_actuals' table or 'q' to quit")

    while True:
        user_query = input("Type your question: ")

        if user_query.lower() in ["q", "quit", "exit"]:
            print("Quitting...")
            break

        sql_query = get_sql_from_ai(user_query)

        result = run_query(sql_query)

        if isinstance(result, str):  # This catches errors
            print(f"Something went wrong: {result}")
        else:
            if result.empty:
                print("Query returned no results.")
            else:
                print("\n--- Results ---")
                print(result)
                print("----------------")

if __name__ == "__main__":
    execute_query()