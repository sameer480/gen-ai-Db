from langchain_text_splitters import CharacterTextSplitter
from dotenv import load_dotenv
load_dotenv()
text = (
    "LangChain is a framework for building GenAI applications. "
    "It helps developers create RAG systems, agents, and chains easily."
)

splitter = CharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=10
)

chunks = splitter.split_text(text)

print("CharacterTextSplitter Output:\n")
for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk)
