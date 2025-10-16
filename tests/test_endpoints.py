
import pytest, subprocess, time, requests
from multiprocessing import Process
import uvicorn, os, signal, sys
import httpx

BACKEND = "http://localhost:8000"
MOCK_API = "http://localhost:8001"

@pytest.fixture(scope="session", autouse=True)
def start_services():
    # Start mock API and backend in background processes using uvicorn
    mock_proc = subprocess.Popen([sys.executable, "-m", "uvicorn", "mock_api.mock_refill_api:app", "--port", "8001"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    backend_proc = subprocess.Popen([sys.executable, "-m", "uvicorn", "backend.app:app", "--port", "8000"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # give them time to start
    time.sleep(2)
    yield
    # Teardown
    mock_proc.terminate()
    backend_proc.terminate()

def test_rx_status_success():
    r = httpx.post(BACKEND + "/chat", json={"session_id":"test","text":"When can I refill RX1001?"}, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert "Refill request created" in data['answer'] or "requires pharmacist review" in data['answer']

def test_rx_not_found():
    r = httpx.post(BACKEND + "/chat", json={"session_id":"test","text":"When can I refill RX9999?"}, timeout=10)
    assert r.status_code == 404 or "Rx not found" in r.text

def test_drug_info_query():
    r = httpx.post(BACKEND + "/chat", json={"session_id":"test","text":"What are the side effects of Lisinopril?"}, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert "angioedema" in data['answer'].lower() or "side effects" in data['answer'].lower()
