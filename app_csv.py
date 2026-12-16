import ollama
import pandas as pd
import streamlit as st

st.title("Customer Review Sentiment Analyzer")

model = st.text_input("Ollama model name", "llama3.2")
file = st.file_uploader("Upload your reviews CSV", type="csv")

if file:
    df = pd.read_csv(file)
    st.dataframe(df)
    column = st.selectbox("Which column has the reviews?", df.columns)

    if st.button("Analyze"):
        results = []
        bar = st.progress(0.0)
        for i, review in enumerate(df[column].fillna("").astype(str)):
            prompt = (
                "Classify this review as Positive, Negative or Neutral. "
                f"Answer with one word only.\n\nReview: {review}"
            )
            reply = ollama.chat(
                model=model,
                messages=[{"role": "user", "content": prompt}],
            )
            results.append(reply["message"]["content"].strip())
            bar.progress((i + 1) / len(df))

        df["sentiment"] = results
        st.dataframe(df)
        st.bar_chart(df["sentiment"].value_counts())
        st.download_button("Download results", df.to_csv(index=False), "results.csv")