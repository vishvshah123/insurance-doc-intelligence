import streamlit as st
import os

from src.extractor import extract_text_from_pdf
from src.nlp import extract_structured_data
from src.similarity import calculate_similarity, find_anomalies

# Page config sets up the clean modern look alongside the .streamlit/config.toml
st.set_page_config(page_title="Insurance Document Intelligence", page_icon="📄", layout="wide")

def main():
    st.title("Insurance Document Intelligence Tool")
    st.markdown("Upload insurance policies (PDF) to extract key points and find similarities.")
    
    tab1, tab2 = st.tabs(["📄 Single Document Analysis", "🔍 Cross-Policy Comparison"])
    
    with tab1:
        st.header("Extract Data from Policy")
        uploaded_file = st.file_uploader("Upload an Insurance Document", type=["pdf"], key="single")
        
        if uploaded_file is not None:
            with st.spinner("Extracting text and processing..."):
                raw_text = extract_text_from_pdf(uploaded_file)
                
                if not raw_text.strip():
                    st.error("Could not extract text. The document might be scanned or empty.")
                else:
                    data = extract_structured_data(raw_text)
                    
                    st.subheader("Extracted Details")
                    
                    # Columns for clean layout
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Policy Number", data["Policy Number"])
                    col2.metric("Insured Name", data["Insured Name"])
                    col3.metric("Premium", data["Premium"])
                    
                    col4, col5, col6 = st.columns(3)
                    col4.metric("Coverage Type", data["Coverage Type"])
                    col5.metric("Duration", data["Duration"])
                    
                    st.markdown("---")
                    col_ex, col_ben = st.columns(2)
                    with col_ex:
                        st.write("**Key Exclusions**")
                        if data["Exclusions"]:
                            for ex in data["Exclusions"]:
                                st.markdown(f"- {ex}")
                        else:
                            st.write("None found.")
                            
                    with col_ben:
                        st.write("**Key Benefits**")
                        if data["Benefits"]:
                            for ben in data["Benefits"]:
                                st.markdown(f"- {ben}")
                        else:
                            st.write("None found.")
                            
                    with st.expander("View Raw Extracted Text"):
                        st.text(raw_text)

    with tab2:
        st.header("Compare Multiple Policies")
        uploaded_files = st.file_uploader("Upload 2 or more Policies", type=["pdf"], accept_multiple_files=True, key="multiple")
        
        if uploaded_files and len(uploaded_files) >= 2:
            if st.button("Analyze & Compare"):
                with st.spinner("Processing documents..."):
                    docs_text = []
                    docs_data = []
                    names = []
                    
                    for f in uploaded_files:
                        text = extract_text_from_pdf(f)
                        docs_text.append(text)
                        docs_data.append(extract_structured_data(text))
                        names.append(f.name)
                        
                    st.subheader("Semantic Similarity Scores")
                    
                    # Calculate similarity against the first document as a baseline
                    base_text = docs_text[0]
                    for i in range(1, len(docs_text)):
                        sim_score = calculate_similarity(base_text, docs_text[i])
                        st.write(f"**{names[0]}** vs **{names[i]}**: `{sim_score * 100:.1f}%` similar")
                        st.progress(sim_score)
                        
                    st.markdown("---")
                    st.subheader("Anomaly and Deviation Detection")
                    anomalies = find_anomalies(docs_data)
                    
                    if anomalies:
                        st.warning("Found deviations across policies in structured fields:")
                        for key, value_map in anomalies.items():
                            st.write(f"**{key}**:")
                            for val, indices in value_map.items():
                                idx_names = [names[i] for i in indices]
                                st.markdown(f"- `{val}` in documents: {', '.join(idx_names)}")
                    else:
                        st.success("No major deviations found in key metadata (Coverage, Duration).")

if __name__ == "__main__":
    main()
