from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_core.documents import Document
from dotenv import load_dotenv
load_dotenv()
# Sample document
docs = [
    Document(
        page_content="LangChain is a framework for building GenAI apps. "
                     "It helps in RAG, agents, and chains.",
        metadata={"source": "notes.txt"}
    )
]

# Create splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=10
)

# Split documents
chunks = splitter.split_documents(docs)

# Print chunks
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}")
    print(chunk.page_content)
    print("Metadata:", chunk.metadata)
