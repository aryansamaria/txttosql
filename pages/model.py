import os
from dotenv import load_dotenv
import sqlite3
import pandas as pd
from openai import OpenAI

# Load environment variables from .env file
#load_dotenv()

# Access API keys
openai_api_key = os.getenv('OPENAI_API_KEY')

client = OpenAI(api_key=openai_api_key)


SCHEMA_PROMPT = """
Table schema for the titanic dataset:
{schema}
"""


def get_ddl(db_name):
    with open(f"./data/{db_name}/schema.sql", "r") as f:
        schema = f.read()

    return SCHEMA_PROMPT.format(schema=schema)


# Function to translate human query to SQL
def translate_to_sql(db_name, human_query):
    schema = get_ddl(db_name)
    response = client.chat.completions.create(
        messages = [
            {
                "role": "user",
                "content": schema + f"Translate the following natural language query to SQL:\n\n{human_query}"
            }
        ],
        model="gpt-3.5-turbo"
    )
    sql_query = response.choices[0].message.content.strip()
    return sql_query


# streamlit run h:\Work\SwanAI\app.py
# Function to execute SQL query
def execute_sql_query(db_name, sql_query):
    try:
        with sqlite3.connect(f"data/{db_name}/db.sqlite") as db_connection:
            result = pd.read_sql_query(sql_query, db_connection)
            return result
    except Exception as e:
        return str(e)

if __name__=="__main__":
    print(get_ddl("sales"))
