import os
import streamlit as st

st.set_page_config(page_title="AI Research Agent", page_icon="🔎", layout="wide")

st.title("🔎 Multi-Agent Research Pipeline")
st.caption("Search → Read → Write → Critique")

model_choice = st.sidebar.radio("Choose model", ["Groq (Llama 3.3 70B)", "Mistral"])
os.environ["MODEL_CHOICE"] = "a" if model_choice.startswith("Groq") else "b"

from pipeline import run_reesearch_pipeline

query = st.text_input("Enter a research topic", placeholder="e.g. Russia Ukraine war")
run_button = st.button("Run Research", type="primary")

if run_button:
    if not query.strip():
        st.warning("Please enter a topic first.")
    else:
        status = st.status("Running pipeline...", expanded=True)

        # Step 1
        status.write("**Step 1 — Search agent is working...**")
        # Step 2
        status.write("**Step 2 — Reader agent is scraping top resources...**")
        # Step 3
        status.write("**Step 3 — Writer is drafting the report...**")
        # Step 4
        status.write("**Step 4 — Critic is reviewing the report...**")

        with st.spinner("This can take a minute..."):
            result = run_reesearch_pipeline(query)

        status.update(label="Pipeline complete ✅", state="complete", expanded=False)

        tab1, tab2, tab3, tab4 = st.tabs(
            ["📄 Final Report", "📝 Critic Feedback", "🔍 Search Result", "🌐 Scraped Content"]
        )

        with tab1:
            st.markdown(result.get("report", "No report generated."))

        with tab2:
            st.markdown(result.get("feedback", "No feedback generated."))

        with tab3:
            st.text(result.get("search_result", "No search result."))

        with tab4:
            st.text(result.get("scraped_content", "No scraped content."))