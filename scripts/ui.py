import streamlit as st
import pandas as pd
from graph.flow import build_graph
from graph.state import AgentState
from tools.google_maps import build_directions_url
from logs import setup_logging

st.set_page_config(page_title="AwesomeAGI Apple Maps Searcher", layout="wide")
log = setup_logging()

st.title("🌍 AwesomeAGI - Apple Maps Searcher")

with st.form("search_form"):
    query = st.text_input("🔍 Search Query", value="software companies")
    city = st.text_input("🏙️ City / Locality", value="San Francisco")
    max_results = st.slider("Max Results", 5, 20, 10)
    headless = st.checkbox("Run Headless", value=True)
    submitted = st.form_submit_button("Run Search")

if submitted:
    state = AgentState(query=query, city=city or None, max_results=max_results, headless=headless)
    with st.spinner("🔎 Running agent... please wait"):
        workflow = build_graph()
        final = workflow.invoke(state.dict())
        results = final.get("results", [])
    if results:
        for r in results:
            if r.get("name"):
                r["directions"] = build_directions_url(r["name"])
        st.success(f"✅ Found {len(results)} results")
        df = pd.DataFrame(results)
        st.dataframe(df, use_container_width=True)
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("💾 Download CSV", csv, "results.csv", "text/csv")
        st.json(results)
    else:
        st.warning("⚠️ No results found.")
