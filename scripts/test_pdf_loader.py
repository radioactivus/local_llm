from app.ingestion.pdf_loader import load_pdf

doc = load_pdf("data/raw/pdf/napomne.pdf")

print(doc["title"])
print(doc["metadata"])
print(doc["text"][:1000])