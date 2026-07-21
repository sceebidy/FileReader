import tempfile
import os

from fastapi import FastAPI, UploadFile, File, HTTPException

from parsers.detector import parse_document

app = FastAPI(title="PDF to JSON Microservice")


@app.post("/convert")
async def convert(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=422, detail="File harus berformat PDF")

    # simpan sementara karena pdfplumber butuh path/file-like
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    try:
        result = parse_document(tmp_path)
    finally:
        os.remove(tmp_path)

    return result


@app.get("/health")
def health():
    return {"status": "ok"}
