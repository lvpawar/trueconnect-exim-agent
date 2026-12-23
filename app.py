from dotenv import load_dotenv

from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from exim_engine import answer_question, calculate_export_cost, build_checklist, score_lead

app = FastAPI(title="Trueconnect EXIM AI Assistant")
BASE = Path(__file__).resolve().parent
load_dotenv(BASE / ".env")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

class Chat(BaseModel):
    message: str = Field(min_length=2, max_length=5000)
class Cost(BaseModel):
    product: str
    quantity: float = Field(gt=0)
    unit: str = "kg"
    purchase_cost: float = Field(ge=0)
    packing_cost: float = Field(default=0, ge=0)
    inland_transport: float = Field(default=0, ge=0)
    documentation: float = Field(default=0, ge=0)
    port_charges: float = Field(default=0, ge=0)
    freight: float = Field(default=0, ge=0)
    insurance: float = Field(default=0, ge=0)
    other_costs: float = Field(default=0, ge=0)
    margin_pct: float = Field(default=15, ge=0, le=500)
    inr_per_foreign_unit: float = Field(default=23, gt=0)
class Checklist(BaseModel):
    product: str
    destination: str
    activity: str = "export"
    food_product: bool = False
class Lead(BaseModel):
    company: str
    country: str
    product_match: int = Field(ge=0, le=5)
    verification: int = Field(ge=0, le=5)
    responsiveness: int = Field(ge=0, le=5)
    payment_confidence: int = Field(ge=0, le=5)

@app.get("/")
def home():
    return FileResponse(BASE / "static" / "index.html")
@app.get("/health")
def health():
    return {"ok": True}
@app.post("/api/chat")
def chat(x: Chat):
    return answer_question(x.message)
@app.post("/api/cost")
def cost(x: Cost):
    return calculate_export_cost(x.model_dump())
@app.post("/api/checklist")
def checklist(x: Checklist):
    return {"checklist": build_checklist(x.product, x.destination, x.activity, x.food_product)}
@app.post("/api/lead-score")
def lead(x: Lead):
    return score_lead(x.model_dump())
