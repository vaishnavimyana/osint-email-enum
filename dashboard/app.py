# dashboard/app.py
import streamlit as st
import pandas as pd
import sqlite3
import altair as alt
import sys, os

# Ensure root folder is in path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from run_scan import demo_run, domain_run

DB = "data/results.db"

st.set_page_config(page_title="OSINT Email Enumeration Dashboard", layout="wide")

st.title("📧 OSINT Email Enumeration — Dashboard")

# -----------------------
# DB Loader Function
# -----------------------
def load_data():
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query("SELECT * FROM emails", conn)
    conn.close()
    return df

# -----------------------
# UI Controls
# -----------------------
domain = st.text_input("Enter a domain to scan (e.g., tesla.com):")

if st.button("🔍 Run Domain Scan"):
    if domain:
        st.write(f"Running Hunter.io scan for: {domain} ⏳")
        try:
            inserted = domain_run(domain)  # this saves to DB
            st.success(f"✅ Scan complete for {domain}. {inserted} emails saved to DB.")
            st.rerun()  # force refresh
        except Exception as e:
            st.error(f"❌ Error: {e}")
    else:
        st.warning("⚠ Please enter a domain before running the scan.")

if st.button("▶ Run Demo Scan"):
    st.write("Running demo scan... Please wait ⏳")
    try:
        demo_run()  # this saves to DB
        st.success("✅ Demo scan complete.")
        st.rerun()  # force refresh
    except Exception as e:
        st.error(f"❌ Error: {e}")

# -----------------------
# Load Data After Scan
# -----------------------
df = load_data()

st.metric("Total addresses", len(df))

if not df.empty:
    st.subheader("📋 Emails Table")
    st.dataframe(df)

    # Risk Category Distribution
    st.subheader("📊 Risk Category Distribution")
    risk_counts = df['risk_category'].value_counts().reset_index()
    risk_counts.columns = ["Risk Category", "Count"]
    chart = alt.Chart(risk_counts).mark_bar().encode(
        x="Risk Category",
        y="Count",
        tooltip=["Risk Category", "Count"]
    )
    st.altair_chart(chart, use_container_width=True)

    # Risk Score Distribution
    st.subheader("🔥 Risk Score Distribution")
    score_counts = df['risk_score'].value_counts().reset_index()
    score_counts.columns = ["risk_score", "Count"]
    chart2 = alt.Chart(score_counts).mark_bar().encode(
        x="risk_score",
        y="Count",
        tooltip=["risk_score", "Count"]
    )
    st.altair_chart(chart2, use_container_width=True)

    # Summary metrics
    st.metric("Average Risk Score", round(df['risk_score'].mean(), 2))
    st.metric("Highest Risk Score", df['risk_score'].max())
    st.metric("Lowest Risk Score", df['risk_score'].min())

