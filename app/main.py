# main.py
# FastAPI backend

from fastapi import FastAPI
from pydantic import BaseModel
from .agent import generate_research
from .pdf_generator import save_pdf

app = FastAPI(title="AI Research Agent")

class ResearchRequest(BaseModel):
    topic: str


@app.post("/research")
def research(req: ResearchRequest):

    # generate report
    report, sources = generate_research(req.topic)

    # save PDF
    pdf_file = save_pdf(req.topic, report)

    return {
        "topic": req.topic,
        "report": report,
        "sources": sources,
        "pdf_report": pdf_file
    }