from pypdf import PdfReader
from pdf2image import convert_from_path
import pytesseract
# from langchain.schema import Document
from langchain_core.documents import Document
import os


def extract_text_from_pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()

    return text.strip()


def ocr_pdf(pdf_path: str) -> str:
    images = convert_from_path(pdf_path)
    ocr_text = ""

    for img in images:
        ocr_text += pytesseract.image_to_string(img)

    return ocr_text.strip()


def load_pdf_as_documents(pdf_path: str):
    text = extract_text_from_pdf(pdf_path)

    if not text:
        print("⚠️ No text found, running OCR...")
        text = ocr_pdf(pdf_path)

    return [Document(page_content=text, metadata={"source": pdf_path})]





# def load_all_pdfs(pdf_dir: str) -> list[Document]:
#     documents = []

#     if not os.path.exists(pdf_dir):
#         return documents

#     for filename in os.listdir(pdf_dir):
#         if not filename.lower().endswith(".pdf"):
#             continue

#         pdf_path = os.path.join(pdf_dir, filename)

#         # ⛔ Safety check
#         if not os.path.isfile(pdf_path):
#             continue

#         reader = PdfReader(pdf_path)

#         for page_number, page in enumerate(reader.pages):
#             text = page.extract_text()
#             if text and text.strip():
#                 documents.append(
#                     Document(
#                         page_content=text,
#                         metadata={
#                             "source": filename,
#                             "page": page_number
#                         }
#                     )
#                 )

#     return documents
