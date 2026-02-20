import streamlit as st
import pandas as pd
import datetime

st.set_page_config(page_title="Study Tracker", page_icon="📚", layout="centered")

st.title("📚 Student Study Tracker")
st.write("Track your daily study hours and subjects easily!")

# Sidebar
st.sidebar.header("Add Study Record")

name = st.sidebar.text_input("Student Name")
subject = st.sidebar.selectbox("Subject", ["Maths", "Physics", "Chemistry", "Biology", "English"])
hours = st.sidebar.slider("Study Hours", 1, 12, 2)
date = st.sidebar.date_input("Date", datetime.date.today())

if st.sidebar.button("Add Record"):
    new_data = pd.DataFrame({
        "Name": [name],
        "Subject": [subject],
        "Hours": [hours],
        "Date": [date]
    })
    try:
        old_data = pd.read_csv("study_data.csv")
        updated_data = pd.concat([old_data, new_data], ignore_index=True)
    except:
        updated_data = new_data

    updated_data.to_csv("study_data.csv", index=False)
    st.success("Record Added Successfully!")

# Display Data
st.header("📊 Study Records")

try:
    data = pd.read_csv("study_data.csv")
    st.dataframe(data)

    st.subheader("Total Study Hours by Subject")
    chart_data = data.groupby("Subject")["Hours"].sum()
    st.bar_chart(chart_data)

except:
    st.info("No records available yet.")

st.markdown("---")
st.write("Created using Streamlit 🚀")