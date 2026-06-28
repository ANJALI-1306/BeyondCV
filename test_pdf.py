from src.preprocessing.pdf_reader import PDFReader

text = PDFReader.extract_text("sample_resume.pdf")

print(text[:1000])