import streamlit as st
from ai_engine import get_sql_from_ai
from query_executor import execute_query

# Page Configuration
st.set_page_config(page_title="FP&A AI Assistant", layout="wide")
st.title("📊 Financial Data AI Assistant")
st.write("Ask questions about the `financial_actuals` table in plain English.")

user_question = st.chat_input("e.g., What was our total marketing spend in 2025?")

if user_question:
    with st.chat_message("user"):
        st.write(user_question)

    with st.spinner("Processing..."):
        try:
            results = execute_query(user_question)
            generated_sql = get_sql_from_ai(user_question)
        except Exception as e:
            results = f"Pipeline failure: {e}"
            generated_sql = "Could not generate SQL."

    with st.chat_message("assistant"):
        tab1, tab2 = st.tabs(["📈 Data Results", "💻 Generated SQL"])

        with tab1:
            if len(results) == 1 and len(results.columns) == 1:
                value = results.iloc[0, 0]
                col_name = results.columns[0].upper()

                st.metric(label=f"TOTAL {col_name}", value=f"${value:,.2f}")

            elif isinstance(results, str):
                st.error("⚠️ Database Access Restricted")
                st.markdown(f"**Reason:** {results}")

            elif not results.empty:
                st.dataframe(results, width="stretch", hide_index=True)

            else:
                st.info("Query executed successfully but returned zero matching records.")

        with tab2:
            st.code(generated_sql, language="sql")