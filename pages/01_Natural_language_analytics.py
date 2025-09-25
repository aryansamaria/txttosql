import streamlit as st
import pandas as pd
from model import translate_to_sql, execute_sql_query
import numpy as np

# Custom CSS styling for a better-looking page and radio buttons
st.markdown(
    """
    <style>
        body { background-color: #f4f7fa; }
        .stButton>button {
            background-color: #4CAF50;
            color: white;
            font-size: 16px;
            border-radius: 8px;
            padding: 12px;
            width: 200px;
        }
        .stTitle { 
            font-family: 'Verdana', sans-serif; 
            color: #333333; 
        }
        .stSubheader {
            font-family: 'Arial', sans-serif;
            font-size: 18px;
            color: #3a3a3a;
            padding-bottom: 10px;
        }
        .stRadio>label {
            font-size: 18px;
            color: #4CAF50;
        }
        .stTextArea>label {
            font-size: 16px;
            color: #333;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Streamlit app
st.title("Natural Language Analytics")

# Database selection
db_name = st.selectbox("Select a database", ["titanic"])

# Predefined questions for the Titanic database
questions = [
    "How many passengers are there in each class?",
    "What is the average age of passengers in each class?",
    "How many passengers embarked from each port?",
    "What is the total fare collected for each class?",
    "What is the distribution of passenger ages?",
    "Use a pivot table to display the total fare collected, grouped by embarkation port and passenger class.",
    "What is the average fare by embarked port?"
]


# pivot_options = [
#     "PssemgerId",
#     "Survived",
#     "Pclass",
#     "Name",
#     "Sex",
#     "Age",
#     "SibSp",
#     "Parch",
#     "Ticket",
#     "Fare",
#     "Cabin",
#     "Embarked"
# ]

# Select a question
st.subheader("Select a question to run:")
selected_question = st.selectbox(
    "Choose a question:", 
    questions, 
    index=0  # Optionally set the default selected question
)

# Display selected question in a text box that can be edited
question_to_execute = st.text_area(
    label="Edit your selected question:",
    value=selected_question,
    height=100
)


def parse_sql(sql_query):
    # Parse the SQL query to extract the table name
    sql_query = sql_query.lower()
    groupby_cols = sql_query.split("group by")[1].split(",")
    return groupby_cols

# Translate and execute SQL
if st.button("Translate and Execute"):
    if question_to_execute:
        # Translate the selected question to SQL
        sql_query = translate_to_sql(db_name, question_to_execute).lower()
        st.subheader("Translated SQL Query")
        st.code(sql_query, language='sql')

        # Execute the SQL query and display results
        st.subheader("Query Results")
        query_result = execute_sql_query(db_name, sql_query)
        

        # Check if query_result is a DataFrame
        if isinstance(query_result, pd.DataFrame):
            if "pivot" in question_to_execute.lower():
                # Display pivot table
                # st.dataframe(query_result, hide_index=True)

                pivot_df = query_result.pivot_table(index=["Embarked"], columns=["Pclass"], values="totalfare", aggfunc=np.sum)
                
                st.dataframe(query_result, hide_index=True)

                st.dataframe(pivot_df)
            else:
                st.dataframe(query_result, hide_index=True)
        elif isinstance(query_result, str):
            # Handle the case where it's an error message (string)
            st.error(f"Error: {query_result}")
        else:
            st.error("Unknown result format.")  
                
    else:
        st.error("Please select or edit a question.")
