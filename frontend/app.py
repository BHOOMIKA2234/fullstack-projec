import streamlit as st
import pandas as pd
import os

DATA_CSV = os.path.join(os.path.dirname(__file__), "..", "data", "data.csv")

st.set_page_config(page_title="Invoice Extractor", layout="wide")

st.title("📊 Invoice Data Viewer")

if os.path.exists(DATA_CSV):
    df = pd.read_csv(DATA_CSV)
    st.success("✅ Data Loaded Successfully!")
    st.dataframe(df, use_container_width=True)

    # Download button
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download CSV",
        data=csv,
        file_name="invoice_data.csv",
        mime="text/csv",
    )
else:
    st.warning("⚠️ No data.csv found. Run the backend first!")
