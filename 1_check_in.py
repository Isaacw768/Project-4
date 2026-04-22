# You are given lots of starting functions so you don't need to rewrite most of
# the logic from your previous project.
import streamlit as st
from datetime import datetime
from db_setup_and_helpers import (
    clean_phone_number,
    get_customer_if_exists,
    get_all_stylists,
    get_index_of_most_recent_stylist,
    pretend_to_get_a_haircut,
    hairstyles_dict,
    Appointment,
    Customer,
)

# Add "current_view" to session_state if it isn't already there
if 'current_view' not in st.session_state:
    st.session_state['current_view'] = 'enter_phone_number'

# =======================
# ENTER PHONE NUMBER VIEW
# =======================
# Check session_state for 'enter_phone_number'. If True, then display this view.
if st.session_state.get('current_view') == 'enter_phone_number':
    st.title("Check In")
    st.write("Welcome to Incredible Cuts! Please enter your phone number to check in")
 
    with st.form("phone_form"):
        phone_input = st.text_input("Enter your phone number. It must be 10 digits long")
        submitted = st.form_submit_button("Submit")
 
    if submitted:
        cleaned = clean_phone_number(phone_input)
        if cleaned is None:
            st.warning("That wasn't a 10 digit number, try again")
        else:
            customer = get_customer_if_exists(cleaned)
            if customer is None:
                st.session_state['customer_phone_number'] = cleaned
                st.session_state['current_view'] = 'new_customer'
                st.rerun()
            else:
                st.session_state['customer'] = customer
                st.session_state['current_view'] = 'select_options'
                st.rerun()

# =================
# NEW CUSTOMER VIEW
# =================
elif st.session_state.get('current_view') == 'new_customer':
    st.markdown("## Welcome! Fill out your information so we can serve you better:")
 
    with st.form("new_customer_form"):
        first_name = st.text_input("First Name")
        last_name = st.text_input("Last Name")
        gender = st.selectbox("Gender", ["M", "F"])
        submitted = st.form_submit_button("Submit")
 
    if submitted:
        customer_obj = Customer.create(
            c_first_name=first_name,
            c_last_name=last_name,
            c_phone_number=st.session_state.get('customer_phone_number'),
            c_gender=gender
        )
        st.session_state['customer'] = customer_obj
        st.session_state['current_view'] = 'select_options'
        st.rerun()

# ===================
# SELECT OPTIONS VIEW
# ===================
elif st.session_state.get('current_view') == 'select_options':
    customer_obj = st.session_state.get('customer')
    st.markdown(f"## {customer_obj.get_customer_message()}")
 
    list_of_stylists = get_all_stylists()
    list_of_haircuts = list(hairstyles_dict.keys())
 
    appt_obj = customer_obj.get_most_recent_appointment()
 
    with st.form("select_options_form"):
        if appt_obj is not None:
            st.markdown("### We've pre-selected the stylist and hairstyle you got last time, but feel free to choose any other if you'd like:")
            stylist_index = get_index_of_most_recent_stylist(appt_obj)
            hairstyle_index = list_of_haircuts.index(appt_obj.a_haircut_type)
        else:
            st.markdown("### Choose your preferred stylist and hairstyle:")
            stylist_index = None
            hairstyle_index = None
 
        chosen_stylist = st.selectbox("Choose a stylist", list_of_stylists, index=stylist_index)
        chosen_hairstyle = st.selectbox("Choose a hairstyle", list_of_haircuts, index=hairstyle_index)
        submitted = st.form_submit_button("Submit")
 
    if submitted:
        st.session_state['chosen_stylist'] = chosen_stylist
        st.session_state['chosen_hairstyle'] = chosen_hairstyle
        st.session_state['current_view'] = 'getting_haircut'
        st.rerun()

# ====================
# GETTING HAIRCUT VIEW
# ====================
# this one is just for fun, so here it is already written
elif st.session_state.get('current_view') == 'getting_haircut':
    pretend_to_get_a_haircut()
    st.session_state['current_view'] = 'check_out'
    st.rerun()

# ==============
# CHECK OUT VIEW
# ==============
elif st.session_state.get('current_view') == 'check_out':
    customer_obj = st.session_state.get('customer')
    st.markdown(f"## Thank you for choosing Incredible Cuts, {customer_obj.c_first_name}")
 
    with st.form("check_out_form"):
        satisfaction_input = st.selectbox("Were you satisfied with your haircut?", ["Yes", "No"])
        submitted = st.form_submit_button("Submit")
 
    if submitted:
        satisfaction = True if satisfaction_input == "Yes" else False
        Appointment.create(
            a_haircut_type=st.session_state.get('chosen_hairstyle'),
            a_date_time=datetime.today(),
            a_payment=hairstyles_dict.get(st.session_state.get('chosen_hairstyle')),
            a_satisfied=satisfaction,
            c_id=customer_obj.c_id,
            s_id=st.session_state['chosen_stylist'].s_id
        )
        st.session_state['current_view'] = 'enter_phone_number'
        st.rerun()