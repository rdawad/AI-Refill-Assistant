
# AI Prescription & Refill Assistant - Enhanced POC Repo

This enhanced repository includes:
- FastAPI backend with LangChain + Chroma retriever for RAG.
- Mock Refill API (FastAPI).
- Streamlit patient chat UI and pharmacist UI for escalations.
- Ingest pipeline to build embeddings into Chroma (requires OpenAI API key).
- Expanded synthetic corpus for common medications and policies.
- Automated pytest-based test suite with example scenarios.

## Setup (local)

1. Create and activate a Python virtual environment:
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. Create a `.env` file at the repo root with your OpenAI key for embeddings (needed to run ingest and proper RAG):
```
OPENAI_API_KEY=your_openai_api_key_here
```

3. Ingest docs into Chroma (run once):
```bash
python ingest/ingest.py --persist-dir ./chroma_db
```

4. Start services (in separate terminals):
```bash
uvicorn mock_api.mock_refill_api:app --reload --port 8001
uvicorn backend.app:app --reload --port 8000
streamlit run streamlit_app.py
streamlit run pharmacist_ui.py --server.port 8502
```

## Notes
- This POC uses OpenAIEmbeddings by default. You can swap embeddings in `ingest/ingest.py` and `backend/retriever.py`.
- For POC/demo use synthetic data. DO NOT use real PHI without legal review and a BAA with providers.
