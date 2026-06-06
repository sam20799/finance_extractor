import streamlit as st
import pandas as pd
import json
from data_extractor import extractor

st.title("Earnings Extractor")

json_input = st.text_area(label="Insert Your text")
# st.info(json_input)
if st.button("Show Results"):
    try:
        data = extractor(json_input)

        st.subheader("Extracted Data")
        st.json(data)

        df = pd.DataFrame(
            {
                "Actual": [
                    data["revenue_actual"],
                    data["eps_actual"]
                ],
                "Expected": [
                    data["revenue_expected"],
                    data["eps_expected"]
                ]
            },
            index=["Revenue", "EPS"]
        )

        st.subheader("Comparison Table")
        st.table(df)

    except Exception as e:
        st.error(f"Invalid JSON: {e}")