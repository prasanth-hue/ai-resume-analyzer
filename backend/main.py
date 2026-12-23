from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from skills import analyze
import io
app = FastAPI(title="AI Resume Analyzer")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
class Req(BaseModel):
    resume_text: str
    job_description: str
@app.get("/")
def health(): return {"status":"ok","app":"AI Resume Analyzer"}
@app.post("/analyze")
def analyze_text(req: Req): return analyze(req.resume_text, req.job_description)
@app.post("/analyze-file")
async def analyze_file(file: UploadFile = File(...), job_description: str = Form(...)):
    data = await file.read(); text = ""
    if file.filename.lower().endswith(".pdf"):
        from PyPDF2 import PdfReader
        text = "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(data)).pages)
    else:
        text = data.decode("utf-8", errors="ignore")
    return analyze(text, job_description)
