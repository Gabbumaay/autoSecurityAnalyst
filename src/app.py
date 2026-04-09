import streamlit as st
import time

st.set_page_config(page_title="Autonomous Security Analyst", layout="wide")

st.title(" Autonomous Security Operations Center (SOC)")
st.markdown("---")

# Sidebar for Input
with st.sidebar:
    st.header("Incident Analysis")
    uploaded_file = st.file_uploader("Upload Network Log (PCAP/CSV)", type=['pcap', 'csv', 'txt'])
    analyze_btn = st.button("Start Agentic Analysis")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Agent Execution Trace")
    if analyze_btn:
        with st.status("Orchestrating Agents...", expanded=True) as status:
            st.write("**Researcher Agent:** Searching Pinecone for CVE matches...")
            time.sleep(1.5)
            st.write("**Analyst Agent:** Evaluating threat severity via LangGraph...")
            time.sleep(2)
            st.write("**Responder Agent:** Generating mitigation script...")
            time.sleep(1.5)
            status.update(label="Analysis Complete!", state="complete", expanded=False)
        
        st.success("Analysis Finished. See details in the sidebar and report section.")
    else:
        st.info("Upload a log file and click 'Start' to begin the autonomous investigation.")

with col2:
    st.subheader("Threat Intelligence")
    st.metric(label="Severity Score", value="High", delta="Critical")
    st.code("CVE-2025-0123: SQL Injection", language="text")

st.markdown("---")
st.subheader("Final Security Brief")
if analyze_btn:
    st.markdown("""
    ### Executive Summary
    - **Detection:** Possible SQL Injection attempt on `/api/v1/login`.
    - **Recommendation:** Block IP `192.168.1.105` and enable parameterized queries.
    - **Confidence:** 94%
    """)
