import os
from parser import extract_invoice_data, save_to_csv, save_to_excel
from utils import list_pdfs


# Define paths
PDF_FOLDER = os.path.join(os.path.dirname(__file__), "invoices")
CSV_OUTPUT = os.path.join(os.path.dirname(__file__), "..", "data", "data.csv")
EXCEL_OUTPUT = os.path.join(os.path.dirname(__file__), "..", "data", "output.xlsx")

def run_backend():
    print("🔍 Scanning invoices folder...")
    pdf_files = list_pdfs(PDF_FOLDER)

    if not pdf_files:
        print("⚠️ No PDF files found in invoices/")
        return

    extracted_data = []
    for pdf in pdf_files:
        print(f"📄 Processing {pdf}...")
        extracted_data.append(extract_invoice_data(pdf))

    # Save outputs
    save_to_csv(extracted_data, CSV_OUTPUT)
    save_to_excel(extracted_data, EXCEL_OUTPUT)

if __name__ == "__main__":
    run_backend()
