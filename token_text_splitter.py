from langchain_text_splitters import TokenTextSplitter

text = (
    "LangChain is a framework for building GenAI applications. "
    "It helps developers create RAG systems, agents, and chains easily."
)

splitter = TokenTextSplitter(
    chunk_size=20,
    chunk_overlap=5
)

chunks = splitter.split_text(text)

print("TokenTextSplitter Output:\n")
for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk)
