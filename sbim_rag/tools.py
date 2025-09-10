from dotenv import load_dotenv
import chromadb
import os
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain.tools.retriever import create_retriever_tool

load_dotenv()

chroma_client = chromadb.CloudClient(
  api_key=os.getenv("chromadb_api_key"),
  tenant = os.getenv("chroma_tenant"),
  database='rct_rag'
)

vector_store = Chroma(
    client = chroma_client,
    collection_name="summary",
)

retriever=vector_store.as_retriever()

retriever_tool = create_retriever_tool(
    retriever= retriever,
    name = "database_search",
    description= "Retrieve most relevant protocol studies based on the query",
)