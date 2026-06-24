from dotenv import load_dotenv
from ai_engine import get_sql_from_ai
from query_executor import run_query

load_dotenv()

def execute_query(user_query):

    sql_query = get_sql_from_ai(user_query)

    result_of_query = run_query(sql_query)

    return result_of_query

if __name__ == "__main__":

    print("Type your question about the 'financial_actuals' table or 'q' to quit")

    while True:
        query = input("Type here your question or q to quit: ")
        if query.lower() in ["q", "quit", "exit"]:
            print("Quitting...")
            break

        result = execute_query(query)

        if isinstance(result, str):
            print(f"Something went wrong: {result}")
        else:
            if result.empty:
                print("Query returned no results.")
            else:
                print("\n--- Results ---")
                print(result)
                print("----------------")