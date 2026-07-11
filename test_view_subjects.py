import streamlit as st

from modules.assign_subject import show_assign_subject

st.set_page_config(
    page_title="Assign Subjects"
)

show_assign_subject()