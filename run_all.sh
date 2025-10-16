
#!/bin/bash
echo "Run the following commands in separate terminals:"
echo "python -m uvicorn mock_api.mock_refill_api:app --reload --port 8001"
echo "python -m uvicorn backend.app:app --reload --port 8000"
echo "streamlit run streamlit_app.py"
echo "streamlit run pharmacist_ui.py --server.port 8502"
echo "To ingest docs into Chroma (requires OPENAI_API_KEY): python ingest/ingest.py --persist-dir ./chroma_db"
