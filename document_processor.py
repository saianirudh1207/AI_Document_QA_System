
import fitz
import json
import os

# PDF file location
PDF_PATH = "documents/msruas-examination-regulations.pdf"

# Knowledge Base output location
OUTPUT_PATH = "knowledge_base/extracted_data.json"


def extract_document():

    if not os.path.exists(PDF_PATH):
        print("Error: PDF file not found!")
        print("Check the documents folder.")
        return

    # Open PDF
    pdf = fitz.open(PDF_PATH)

    extracted_data = []

    print("Starting PDF extraction...\n")

    # Extract each page
    for page_number, page in enumerate(pdf, start=1):

        text = page.get_text("text")

        if text.strip():

            extracted_data.append({
                "page_number": page_number,
                "content": text.strip()
            })

        print(f"Processed page {page_number}")

    # Create output folder
    os.makedirs("knowledge_base", exist_ok=True)

    # Save extracted information
    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:

        json.dump(
            extracted_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    pdf.close()

    print("\nPDF extraction completed!")
    print("Total pages:", len(extracted_data))
    print("Knowledge data saved:", OUTPUT_PATH)


if __name__ == "__main__":
    extract_document()
