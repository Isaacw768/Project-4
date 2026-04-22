# Set up the 2 pages of your app here.
# Then, in the terminal when you launch streamlit, use this .py file:
# streamlit run 0_salon_app.py
import streamlit as st
 
check_in_page = st.Page("1_check_in.py", title="Customer Check-In")
manager_page = st.Page("2_manager_tools.py", title="Manager Tools")
 
nav = st.navigation([check_in_page, manager_page], position="top")
nav.run()