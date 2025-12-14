from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv
load_dotenv()
docs = [
    Document(page_content="LangChain is a framework"),
    Document(page_content="Python is a programming language")
]

embeddings = OpenAIEmbeddings()
faiss_db = FAISS.from_documents(docs, embeddings)

results = faiss_db.similarity_search("What is LangChain?", k=1)
print(results[0].page_content)
