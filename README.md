# Customer Review Sentiment Analyzer

A Streamlit app that labels customer reviews as Positive, Negative or Neutral using a local AI model through Ollama. No API key is needed.

## Features
- Upload a CSV of reviews
- Choose the column to analyze
- View results in a table and bar chart
- Download the results as a CSV

## Tools
Python, Streamlit, pandas, Ollama (llama3.2)

## How to run
1. Install [Ollama](https://ollama.com/download)
2. Download the model: `ollama pull llama3.2`
3. Install the packages: `pip install -r requirements.txt`
4. Start the app: `streamlit run app_csv.py`
5. Upload `reviews.csv`

## Limitations
The model can label some reviews incorrectly, so check important results.
