
from fastapi import FastAPI, HTTPException, Body
import json, os
from pydantic import BaseModel
from typing import Optional
import uuid

app = FastAPI(title='Mock Refill API (POC)')
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
with open(os.path.join(DATA_DIR, 'mock_rx.json'), 'r') as f:
    MOCK_RX = {r['rx_number'].upper(): r for r in json.load(f)}

class RefillRequest(BaseModel):
    rx_number: str
    requested_by: Optional[str] = None
    requested_on: Optional[str] = None
    notes: Optional[str] = None

REFILL_DB = {}

@app.get('/api/v1/rx/{rx_number}')
def get_rx(rx_number: str):
    rx_number = rx_number.upper()
    if rx_number in MOCK_RX:
        return MOCK_RX[rx_number]
    else:
        raise HTTPException(status_code=404, detail='Rx not found')

@app.post('/api/v1/refill-requests', status_code=201)
def create_refill(req: RefillRequest):
    rx = req.rx_number.upper()
    if rx not in MOCK_RX:
        raise HTTPException(status_code=404, detail='Rx not found')
    request_id = 'RR-' + str(uuid.uuid4())[:8]
    entry = {'request_id': request_id, 'rx_number': rx, 'status': 'pending_pharmacist_review'}
    REFILL_DB[request_id] = entry
    return entry

@app.post('/api/v1/escalations', status_code=201)
def create_escalation(payload: dict = Body(...)):
    esc_id = 'ESC-' + str(uuid.uuid4())[:8]
    # In a real system we'd record the escalation; here we return an id
    return {'escalation_id': esc_id, 'assigned_to': 'pharmacist_queue'}
