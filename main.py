import streamlit as st
from pypdf import PdfReader
import pandas as pd
import re

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file is not None:

    uploaded_file.seek(0)

    reader = PdfReader(uploaded_file)

    full_text = ""

    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"

    lines = full_text.split("\n")

    cleaned_rows = []

    for line in lines:
        line = line.strip()

        if not line or "," not in line:
            continue

        line = re.sub(r"\s+", " ", line)

        line = re.sub(r"[^A-Za-z0-9,@.\- ]", "", line)

        line = re.sub(r"\s*,\s*", ",", line)

        cleaned_rows.append(line)

    if len(cleaned_rows) > 1:

        data = [row.split(",") for row in cleaned_rows]

        df = pd.DataFrame(data[1:], columns=data[0])

        df.columns = df.columns.str.strip()
        df = df.apply(lambda col: col.str.strip() if col.dtype == "object" else col)

        st.success("Successful")
        st.dataframe(df,hide_index=True)

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download CSV",
            csv,
            "output.csv",
            "text/csv"
        )
    else:
        st.error("No valid data found.")