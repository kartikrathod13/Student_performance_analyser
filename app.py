import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Student Performance Analyser", layout="wide")
st.title("📊 Student Performance Analyser")
st.write("Apna student report analyse karo - graphs ke saath")

# CSV Load karo
try:
    df = pd.read_csv("student_report.csv")
except:
    st.error("student_report.csv nahi mili!")
    st.stop()

st.subheader("1. Pura Data")
st.dataframe(df, use_container_width=True)

st.subheader("2. Quick Stats")
col1, col2, col3 = st.columns(3)
col1.metric("Total Students", len(df))
# numeric column dhoond ke average nikalo
numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
if len(numeric_cols) > 0:
    col2.metric(f"Avg {numeric_cols[0]}", round(df[numeric_cols[0]].mean(), 2))
    col3.metric(f"Highest {numeric_cols[0]}", df[numeric_cols[0]].max())

st.subheader("3. Graphs")
if len(numeric_cols) >= 1:
    selected_col = st.selectbox("Kaunsa column dekhna hai?", numeric_cols)
    fig = px.histogram(df, x=selected_col, title=f"{selected_col} Distribution")
    st.plotly_chart(fig, use_container_width=True)

    if len(numeric_cols) >= 2:
        fig2 = px.scatter(df, x=numeric_cols[0], y=numeric_cols[1], title=f"{numeric_cols[0]} vs {numeric_cols[1]}")
        st.plotly_chart(fig2, use_container_width=True)

st.subheader("4. Student Search")
search = st.text_input("Student ka naam likho")
if search:
    result = df[df.astype(str).apply(lambda x: x.str.contains(search, case=False)).any(axis=1)]
    st.dataframe(result)
