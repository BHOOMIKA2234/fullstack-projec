import pdfplumber
import pandas as pd

def extract_invoice_data(pdf_path):
    """
    Extracts text from a PDF invoice and returns structured data.
    For now, it pulls all text into one column. Later you can customize.
    """
    text_data = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text_data.append(page.extract_text())

    return {
        "file_name": pdf_path.split("/")[-1],
        "content": "\n".join(text_data)
    }

def save_to_csv(data, output_path):
    """Save extracted data to CSV."""
    df = pd.DataFrame(data)
    df.to_csv(output_path, index=False)
    print(f"✅ Saved extracted data to {output_path}")

def save_to_excel(data, output_path):
    """Save extracted data to Excel."""
    df = pd.DataFrame(data)
    df.to_excel(output_path, index=False)
    print(f"✅ Saved extracted data to {output_path}")
