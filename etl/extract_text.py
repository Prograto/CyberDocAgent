import pdfplumber
import json

def extract_text(pdf_path):

    pages = []

    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):

            text = page.extract_text()

            pages.append({
                "page": i+1,
                "text": text
            })

    with open("../data/pages.json","w") as f:
        json.dump(pages,f)

    print("Text extracted")


if __name__ == "__main__":
    extract_text("../data/cyber_report.pdf")