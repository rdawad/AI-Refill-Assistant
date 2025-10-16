
# import os, json, argparse
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# #from langchain.embeddings import OpenAIEmbeddings
# #from langchain.embeddings import AzureOpenAIEmbeddings
# from langchain_community.embeddings import AzureOpenAIEmbeddings
# from langchain.vectorstores import Chroma


# def run_ingest(persist_dir: str):
#     data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
#     with open(os.path.join(data_dir, 'docs.json'), 'r') as f:
#         docs = json.load(f)
#     texts = []
#     metadatas = []
#     for d in docs:
#         splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
#         parts = splitter.split_text(d['text'])
#         for i,p in enumerate(parts):
#             texts.append(p)
#             metadatas.append({'title': d['title'], 'source': d['source'], 'doc_id': f"{d['doc_id']}_{i}"})
#     # Use OpenAIEmbeddings by default (requires OPENAI_API_KEY env var)
#     embeddings = AzureOpenAIEmbeddings(
#     azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
#     deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
#     openai_api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#     openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION")
#     )
#     vectordb = Chroma.from_texts(texts, embeddings, persist_directory=persist_dir, metadatas=metadatas)
#     print(f"Ingested {len(texts)} chunks into Chroma at {persist_dir}")

# if __name__ == "__main__":
#     parser = argparse.ArgumentParser()
#     parser.add_argument("--persist-dir", default="./chroma_db", help="Directory to persist Chroma DB")
#     args = parser.parse_args()
#     run_ingest(args.persist_dir)

import os
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_openai import AzureOpenAIEmbeddings
from langchain_community.document_loaders import JSONLoader
load_dotenv()  # Load environment variables from .env file


def run_ingest(persist_dir="./chroma_db"):
    print("🚀 Starting ingestion pipeline...")

    # --- Load JSON Data ---
    # Assumes your data/docs.json looks like: [{"text": "Drug refill process..."}, {"text": "Side effects info..."}]
    loader = JSONLoader(
        file_path="data/docs.json",
        jq_schema=".[] | {page_content: .text, metadata: {source: .source}}",
        text_content=False,
    )
    docs = loader.load()

    print(f"✅ Loaded {len(docs)} documents")

    # --- Initialize Azure Embeddings ---
    embeddings = AzureOpenAIEmbeddings(
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        openai_api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    )

    # --- Create and Persist Vector Store ---
    vectorstore = Chroma.from_documents(docs, embeddings, persist_directory=persist_dir)
    vectorstore.persist()

    print(f"✅ Ingestion complete! Chroma DB saved at {persist_dir}")

if __name__ == "__main__":
    run_ingest()

