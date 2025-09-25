import sqlite3
import pandas as pd
from openai import OpenAI
from constants import ROOT_DIR, SCHEMA_PROMPT

client  = OpenAI()

def get_ddl(db_name):
    with open(ROOT_DIR / f"./data/{db_name}/schema.sql", "r") as f:
        schema = f.read()
    return schema

# Function to translate human query to SQL
def translate_to_sql(db_name, human_query):
    schema = get_ddl(db_name)
    prompt = SCHEMA_PROMPT.format(
        db_name=db_name,
        schema=schema,
        human_query=human_query
    )
    response = client.chat.completions.create(
        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="gpt-4o-mini"
    )
    content = response.choices[0].message.content.strip()

    sql_query = content.split("```")[1].split("sql")[1]
    return sql_query

def translate_to_sql_lc():
    pass 


# Function to execute SQL query
def execute_sql_query(db_name, sql_query):
    try:
        with sqlite3.connect(ROOT_DIR / f"data/{db_name}/db.sqlite") as db_connection:
            result = pd.read_sql_query(sql_query, db_connection)
            return result
    except Exception as e:
        return str(e)


def test_e2e(db_name, query):
    sql_query = translate_to_sql(db_name, query)
    result = execute_sql_query(db_name, sql_query)
    return result


if __name__=="__main__":
    answer = test_e2e("titanic", "how many people survived ?")
    print(answer)
