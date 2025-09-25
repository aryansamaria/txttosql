import streamlit as st

pg = st.navigation([
  st.Page("01_Natural_language_analytics.py"), 
  st.Page("02_Natural_language_charts.py")
  ])

pg.run()
