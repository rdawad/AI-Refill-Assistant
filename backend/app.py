import os, json, re
from fastapi import FastAPI
from pydantic import BaseModel
from backend.retriever import get_retriever

CHROMA_DIR = os.getenv("CHROMA_DIR", "./chroma_db")
RX_JSON_PATH = "data/mock_rx.json"

# Load mock RX data
with open(RX_JSON_PATH) as f:
    rx_data = json.load(f)

# FastAPI app
app = FastAPI(title="Prescription Refill AI Backend")
retriever = get_retriever(persist_directory=CHROMA_DIR, search_k=4)

# Request schema
class ChatRequest(BaseModel):
    session_id: str
    text: str

# RX helpers
def extract_rx_number(text: str):
    match = re.search(r"(RX\d+)", text, re.IGNORECASE)
    return match.group(1).upper() if match else None

def get_rx_info(rx_number: str):
    for rx in rx_data:
        if rx["rx_number"] == rx_number:
            return rx
    return None

# Chat endpoint
@app.post("/chat")
def chat(req: ChatRequest):
    text = req.text
    rx_number = extract_rx_number(text)

    if rx_number:
        rx_info = get_rx_info(rx_number)
        if rx_info:
            answer = (
                f"{rx_info['medication']} (RX#: {rx_number}) has {rx_info['refills_left']} refill(s) left. "
                f"Last filled on {rx_info['last_fill_date']}. Notes: {rx_info['notes']}"
            )
        else:
            answer = f"RX number {rx_number} not found in your records."
    else:
        answer = "I'm sorry, I couldn't find an RX number in your message. Please provide a valid RX number (e.g., RX12345) for refill information."

    return {"answer": answer}

# Health check
@app.get("/")
def root():
    return {"message": "AI Prescription Refill Backend is running!"}
