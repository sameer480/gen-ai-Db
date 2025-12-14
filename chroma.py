from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv
load_dotenv()

# 1️⃣ Create documents
docs = [
    Document(page_content="LangChain is a framework", metadata={"source": "doc1"}),
    Document(page_content="Chroma is a vector database", metadata={"source": "doc2"}),
    Document(page_content="Python is a programming language", metadata={"source": "doc3"}),
]

# 2️⃣ Create embeddings
embeddings = OpenAIEmbeddings()

# 3️⃣ Create Chroma vector DB (persistent)
vector_db = Chroma.from_documents(
    docs,
    embeddings,
    persist_directory="chroma_db"
)

# 4️⃣ Similarity search (top 2)
results = vector_db.similarity_search("What is Chroma?", k=2)

print("\nTop Results:")
for i, doc in enumerate(results):
    print(f"{i+1}. {doc.page_content} (source: {doc.metadata.get('source')})")

# 5️⃣ Optional: Metadata filter
filtered_results = vector_db.similarity_search(
    "LangChain",
    k=1,
    filter={"source": "doc1"}
)

print("\nFiltered Result:")
print(filtered_results[0].page_content)
