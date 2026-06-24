# AI interface for PostgreSQL databases

An interface designed to bridge the gap between finance professionals and raw accounting data. This application translates plain-English financial queries into accurate PostgreSQL queries and displays the results in a dashboard.

Built using Python, Streamlit, and the Google Gemini API, it eliminates the need for manual data extraction or specialized SQL knowledge for everyday financial reporting.

---

## Features

* Natural Language to SQL: Translates complex accounting queries (e.g., "What was our total IT spend in Q4 2025?") into valid PostgreSQL commands.
* UI: A simple dashboard featuring tabular data formatting, and explicit, user-friendly database constraint alerts.

---

## Files

**Main files**:
* `app.py`: The Streamlit web interface.
* `main.py`: Terminal based application.
* `ai_engine.py`: Direct connection to the Gemini API.
* `query_executor.py`: Executes and returns user queries to the Gemini API and establishes connections to PostgreSQL and passes results back as structured dataframes.

**Helper files**
* `.env.example`: Environmental variables that have to be replaced by the users variables.
* `data_generator.py`: Generates random data for testing the application.
* `database_setup.py`: Sets the generated data to the PostgreSQL database.
