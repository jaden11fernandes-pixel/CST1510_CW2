from datetime import datetime
import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage the data")
conn = connect_database()

df = get_all_records(conn)
if df.empty:
    st.info("The database is empty. Run 'python load_data.py' in the terminal first.")
    st.stop()

columns = get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])

with add_tab:
    with st.form("add_form"):
        values = {}
        for column in columns:
            if column in ("row_id", "created_at"):
                continue
            if is_number[column]:
                values[column] = int(st.number_input(column, min_value=0, step=1, value=0))
            else:
                values[column] = st.text_input(column).strip()

        if st.form_submit_button("Add row"):
            if any(not is_number[c] and not values[c] for c in values):
                st.error("Please fill in all text fields.")
            else:
                if "created_at" in columns:
                    values["created_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                add_record(conn, values)
                st.success("Row added.")

with edit_tab:
    row_id = int(st.number_input("row_id (shown on the Data page)", min_value=1, step=1, key="edit_id"))
    column = st.selectbox("column to change", columns, key="edit_col")
    if is_number[column]:
        new_value = int(st.number_input("New value", step=1, value=0, key="edit_number"))
    else:
        new_value = st.text_input("New value", key="edit_text").strip()

    if st.button("Save change"):
        if not is_number[column] and not new_value:
            st.error("New value cannot be empty.")
        else:
            if update_record(conn, row_id, column, new_value):
                st.success("Updated.")
            else:
                st.error("No row has that id.")

with delete_tab:
    delete_id = int(st.number_input("row_id of the row to delete", min_value=1, step=1, key="delete_id"))
    sure = st.checkbox("Yes, delete it for good")
    if st.button("Delete row", disabled=not sure):
        if delete_record(conn, delete_id):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")