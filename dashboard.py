import streamlit as st
import os
import json

BASE_PATH = "outputs/accounts"

st.title("Clara AI Agent Automation Dashboard")

st.write("This dashboard shows generated agent configurations and versions.")

accounts = []

if os.path.exists(BASE_PATH):
    accounts = os.listdir(BASE_PATH)

if not accounts:
    st.warning("No accounts processed yet.")
else:
    st.subheader("Accounts Processed")

    for acc in accounts:

        st.markdown(f"### {acc}")

        acc_path = os.path.join(BASE_PATH, acc)

        v1_path = os.path.join(acc_path, "v1", "agent_spec.json")
        v2_path = os.path.join(acc_path, "v2", "agent_spec.json")

        col1, col2 = st.columns(2)

        if os.path.exists(v1_path):
            with open(v1_path) as f:
                v1_data = json.load(f)

            with col1:
                st.write("Version v1")
                st.json(v1_data)

        if os.path.exists(v2_path):
            with open(v2_path) as f:
                v2_data = json.load(f)

            with col2:
                st.write("Version v2")
                st.json(v2_data)

        st.divider()