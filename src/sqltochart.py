import streamlit as st
import pandas as pd
import altair as alt
from model import translate_to_sql, execute_sql_query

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
st.title("Swan AI")

# Database selection
db_name = st.selectbox("Select a database", ["titanic"])

# Predefined questions for the Titanic database
questions = st.text_input("Enter Your question")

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

# Translate and execute SQL
if st.button("Translate and Execute"):
    if question_to_execute:
        # Translate the selected question to SQL
        sql_query = translate_to_sql(db_name, question_to_execute)
        st.subheader("Translated SQL Query")
        st.code(sql_query, language='sql')

        # Execute the SQL query and display results
        st.subheader("Query Results and Charts")
        query_result = execute_sql_query(db_name, sql_query)

        # Check if query_result is a DataFrame
        if isinstance(query_result, pd.DataFrame):
            st.dataframe(query_result, hide_index=True)

            # Dynamic chart selection based on the question
            if "distribution of passenger ages" in question_to_execute.lower():
                print(query_result)
                chart = alt.Chart(query_result).mark_bar().encode(
                    alt.X("Age", type='quantitative', bin=True),
                    y='count()'
                ).properties(title='Distribution of Passenger Ages')
            elif "distribution of fares" in question_to_execute.lower():
                print(query_result)
                chart = alt.Chart(query_result).mark_bar().encode(
                    x=alt.X('Fare', type='quantitative'),
                    y=alt.Y('num_passengers', type='quantitative')
                ).properties(title='Fare Distribution')
            elif "class by gender" in question_to_execute.lower():
                print(query_result)
                chart = alt.Chart(query_result).mark_bar().encode(
                    x='Pclass',
                    y='count()',
                    color='Sex'
                ).properties(title='Number of Passengers by Class and Gender')
            elif "average fare by embarked port" in question_to_execute.lower():
                print(query_result)
                chart = alt.Chart(query_result).mark_arc().encode(
                        theta=alt.Theta(field="average_fare", type="quantitative"),  # Use correct field
                        color=alt.Color(field="Embarked", type="nominal")).properties(title='Average Fare by Embarked Port')

            else:
                chart = alt.Chart(query_result).mark_line().encode(
                    x=query_result.columns[0],
                    y=query_result.columns[1]
                ).properties(title='Line Chart for Query Result')

            st.altair_chart(chart, use_container_width=True)

        elif isinstance(query_result, str):
            # Handle the case where it's an error message (string)
            st.error(f"Error: {query_result}")
        else:
            st.error("Unknown result format.")
    else:
        st.error("Please select or edit a question.")
