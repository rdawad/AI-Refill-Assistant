
import os
#from langchain.embeddings import OpenAIEmbeddings
from langchain_community.embeddings import OpenAIEmbeddings
import os
from langchain.vectorstores import Chroma
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

def get_retriever(persist_directory: str = "./chroma_db", search_k: int = 4):
    # instantiate embeddings and chroma vectorstore
    embeddings = OpenAIEmbeddings(
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    model="text-embedding-3-large"
    )
    vectordb = Chroma(persist_directory=persist_directory, embedding_function=embeddings)
    retriever = vectordb.as_retriever(search_kwargs={"k": search_k})
    return retriever
