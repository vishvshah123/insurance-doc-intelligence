import spacy
import re

# Load the small english spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    import logging
    logging.warning("SpaCy model 'en_core_web_sm' not found. It should be downloaded.")
    nlp = spacy.blank("en") # fallback

def extract_structured_data(text):
    """
    Given the raw text of an insurance policy, attempts to structure important data.
    
    Args:
        text: Raw text string from the document.
        
    Returns:
        Dictionary with extracted fields.
    """
    data = {
        "Policy Number": "Not Found",
        "Insured Name": "Not Found",
        "Coverage Type": "Not Found",
        "Premium": "Not Found",
        "Duration": "Not Found",
        "Exclusions": [],
        "Benefits": []
    }
    
    doc = nlp(text)
    lines = text.split("\n")
    
    # 1. Pattern matching for basics
    
    # regex matches like 'Policy Number: 12345'
    policy_num_match = re.search(r'(?i)Policy\s*Number:?\s*([A-Z0-9\-]+)', text)
    if policy_num_match:
        data["Policy Number"] = policy_num_match.group(1).strip()
        
    insured_match = re.search(r'(?i)Insured\s*Name:?\s*([A-Za-z\s]+)', text)
    if insured_match:
        # cleanup if it picked up next line
        data["Insured Name"] = insured_match.group(1).split("Coverage")[0].strip()

    coverage_match = re.search(r'(?i)Coverage\s*Type:?\s*(.+)', text)
    if coverage_match:
        data["Coverage Type"] = coverage_match.group(1).strip()
        
    duration_match = re.search(r'(?i)Policy\s*Duration:?\s*(\d+\s*months?)', text)
    if duration_match:
        data["Duration"] = duration_match.group(1).strip()
        
    premium_match = re.search(r'(?i)Total\s*Premium:?\s*\$?((\d{1,3}(,\d{3})*|\d+)(\.\d{2})?)', text)
    if premium_match:
        data["Premium"] = f"${premium_match.group(1)}"

    # 2. Rule-based extraction for Key Clauses (Exclusions and Benefits)
    # We look for sections and grab list items until next section
    current_section = None
    for line in lines:
        line_clean = line.strip()
        if not line_clean:
            continue
            
        lower_line = line_clean.lower()
        if "key exclusions" in lower_line or "exclusions" == lower_line:
            current_section = "Exclusions"
            continue
        elif "key benefits" in lower_line or "benefits" == lower_line:
            current_section = "Benefits"
            continue
        elif lower_line.endswith(":") and len(line_clean) < 30: # some other section header
            current_section = None
            
        if current_section == "Exclusions" and line_clean.startswith("-"):
            data["Exclusions"].append(line_clean.lstrip("- ").strip())
        elif current_section == "Benefits" and line_clean.startswith("-"):
            data["Benefits"].append(line_clean.lstrip("- ").strip())

    return data
