import streamlit as st
from db_setup_and_helpers import get_manager_tools_df, get_all_stylists
import time

st.title("Manager Tools")
st.write("Choose an option:")
 
choice = st.selectbox("", ["View satisfaction rate by stylist", "Terminate a stylist"], index=None)
 
if choice == "View satisfaction rate by stylist":
    st.dataframe(get_manager_tools_df())
 
elif choice == "Terminate a stylist":
    with st.form("terminate_form"):
        stylists = get_all_stylists()
        chosen_stylist = st.selectbox("Select a stylist to terminate", stylists)
        submitted = st.form_submit_button("Terminate")
 
    if submitted:
        st.write(f"You have terminated {chosen_stylist.s_first_name} {chosen_stylist.s_last_name}")
        chosen_stylist.delete_instance()
        time.sleep(1.5)
        st.rerun()