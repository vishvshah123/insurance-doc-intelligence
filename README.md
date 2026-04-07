# Insurance Document Intelligence Tool

An end-to-end NLP and MLOps pipeline designed to analyze, extract structured data from, and compare insurance policy documents.

## Features
- **Data Extraction**: Automatically pulls raw text from complex PDF layouts using `pdfplumber`.
- **Intelligent Parsing**: Utilizes `spaCy` and robust RegEx to identify key fields such as Premium Amounts, Coverage Types, Policy Durations, Exclusions, and Benefits.
- **Semantic Comparison**: Compares multiple policies leveraging `scikit-learn`'s TF-IDF vectorization and Cosine Similarity to output similarity scores.
- **Anomaly Detection**: Automatically flags structural differences and deviations across uploaded policies.
- **Dashboard UI**: Clean, interactive minimal frontend built with `Streamlit`.

## Tech Stack
- **Python 3.x**
- **spaCy** (NLP/Entity Recognition)
- **pdfplumber** (PDF parsing)
- **scikit-learn** (Machine Learning/Similarity)
- **Streamlit** (Frontend)

## How to Run locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Download the required spaCy model:
   ```bash
   python -m spacy download en_core_web_sm
   ```
3. Generate mock test data:
   ```bash
   python scripts/generate_mock_data.py
   ```
4. Run the Streamlit Application:
   ```bash
   streamlit run app.py
   ```
