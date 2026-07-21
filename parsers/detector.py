import pdfplumber
from . import purchase_order, ppab, mis

def detect_doc_type(text: str) -> str:
    """Deteksi jenis dokumen berdasarkan kata kunci di teksnya."""
    upper = text.upper()
    if "PURCHASE ORDER" in upper:
        return "PURCHASE_ORDER"
    if "MATERIAL ISSUED SLIP" in upper:
        return "MIS"
    if "PPAB" in upper or "PEMAKAIAN ANGGARAN BELANJA" in upper:
        return "PPAB"
    return "UNKNOWN"


def parse_document(file_path: str) -> dict:
    with pdfplumber.open(file_path) as pdf:
        full_text = "\n".join(page.extract_text() or "" for page in pdf.pages)

    doc_type = detect_doc_type(full_text)
    if doc_type == "PURCHASE_ORDER":
        return purchase_order.parse(full_text)
    elif doc_type == "PPAB":
        return ppab.parse(full_text)
    elif doc_type == "MIS":
        return mis.parse(full_text)
    else:
        return {"doc_type": "UNKNOWN", "raw_text": full_text}
