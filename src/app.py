import streamlit as st
import pandas as pd
from model import translate_to_sql, execute_sql_query


# Streamlit app
st.title("Swan AI")


db_name = st.selectbox("Select an option", ["titanic", "sales"])

if db_name == "titanic":
    value = "How many passengers are there in each class?"
elif db_name == "sales": 
    value = "How many sales ids are there for customer id 80?"
else:
    value = ""

human_query = st.text_input(
    "Enter your query in natural language:", 
    value = value
)

if st.button("Translate and Execute"):
    if human_query:
        sql_query = translate_to_sql(db_name, human_query)
        st.subheader("Translated SQL Query")
        st.code(sql_query, language='sql')

        st.subheader("Charts")
        query_result = execute_sql_query(db_name, sql_query)
        if len(query_result.columns) < 2:
             st.dataframe(query_result, hide_index=True)
        else:
            xcol = query_result.columns[0]
            ycol = query_result.columns[1]
            if isinstance(query_result, pd.DataFrame):
                st.dataframe(query_result, hide_index=True)
                st.bar_chart(query_result, x=xcol, y=ycol)
            else:
                st.error(query_result)
    else:
        st.error("Please enter a query.")



