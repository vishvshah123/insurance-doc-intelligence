import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

def create_policy_pdf(filename, policy_data):
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = styles['Heading1']
    subtitle_style = styles['Heading2']
    body_style = styles['BodyText']
    
    story = []
    
    # Title
    story.append(Paragraph(f"Insurance Policy Document", title_style))
    story.append(Spacer(1, 12))
    
    # Header Information
    story.append(Paragraph(f"<b>Policy Number:</b> {policy_data['policy_number']}", body_style))
    story.append(Paragraph(f"<b>Insured Name:</b> {policy_data['insured_name']}", body_style))
    story.append(Paragraph(f"<b>Coverage Type:</b> {policy_data['coverage_type']}", body_style))
    story.append(Paragraph(f"<b>Policy Duration:</b> {policy_data['duration']} months", body_style))
    story.append(Paragraph(f"<b>Total Premium:</b> ${policy_data['premium']}", body_style))
    story.append(Spacer(1, 12))
    
    # Coverage Details
    story.append(Paragraph("Coverage Details", subtitle_style))
    for detail in policy_data['coverage_details']:
        story.append(Paragraph(f"- {detail}", body_style))
    story.append(Spacer(1, 12))
    
    # Exclusions
    story.append(Paragraph("Key Exclusions", subtitle_style))
    for exclusion in policy_data['exclusions']:
        story.append(Paragraph(f"- {exclusion}", body_style))
    story.append(Spacer(1, 12))
    
    # Benefits
    story.append(Paragraph("Key Benefits", subtitle_style))
    for benefit in policy_data['benefits']:
        story.append(Paragraph(f"- {benefit}", body_style))
        
    doc.build(story)
    print(f"Created: {filename}")

def main():
    os.makedirs('data', exist_ok=True)
    
    # Policy A - Comprehensive Auto
    policy_a = {
        'policy_number': 'POL-AUTO-98231',
        'insured_name': 'Jane Doe',
        'coverage_type': 'Comprehensive Auto Insurance',
        'duration': 12,
        'premium': 1250,
        'coverage_details': [
            'Collision coverage up to $50,000.',
            'Liability coverage up to $100,000 per accident.',
            'Uninsured motorist coverage.'
        ],
        'exclusions': [
            'Vehicle usage for ridesharing or commercial delivery.',
            'Intentional damage caused by the insured.',
            'Normal wear and tear.'
        ],
        'benefits': [
            'Free roadside assistance.',
            'Rental car reimbursement up to $30/day.'
        ]
    }
    
    # Policy B - Basic Auto (Slightly different wording to test similarity & extraction)
    policy_b = {
        'policy_number': 'POL-AUTO-10944',
        'insured_name': 'John Smith',
        'coverage_type': 'Basic Liability Auto Insurance',
        'duration': 6,
        'premium': 450,
        'coverage_details': [
            'Liability coverage up to $50,000 per accident.',
            'Property damage coverage up to $25,000.'
        ],
        'exclusions': [
            'Collision damage to the insured vehicle.',
            'Vehicle usage for ridesharing or commercial delivery.',
            'Acts of God (e.g., hail, flood).'
        ],
        'benefits': [
            '24/7 customer support.'
        ]
    }

    # Policy C - Health Insurance
    policy_c = {
        'policy_number': 'POL-HLTH-55321',
        'insured_name': 'Alice Johnson',
        'coverage_type': 'Family Health Insurance',
        'duration': 12,
        'premium': 8400,
        'coverage_details': [
            'In-network preventive care covered at 100%.',
            'Specialist visits subject to $50 copay.',
            'Prescription drug coverage included.'
        ],
        'exclusions': [
            'Elective cosmetic surgery.',
            'Experimental medical treatments.',
            'Out-of-network non-emergency care.'
        ],
        'benefits': [
            'Free annual wellness checkup.',
            'Telehealth consultations.'
        ]
    }

    create_policy_pdf('data/policy_A_auto_comprehensive.pdf', policy_a)
    create_policy_pdf('data/policy_B_auto_basic.pdf', policy_b)
    create_policy_pdf('data/policy_C_health.pdf', policy_c)
    
if __name__ == "__main__":
    main()
