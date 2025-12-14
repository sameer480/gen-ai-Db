from langchain_community.document_loaders import PyPDFLoader

from dotenv import load_dotenv
load_dotenv()
loader = PyPDFLoader("notes.pdf")

docs = loader.load()

print("Total pages:", len(docs))

print("\n--- Page 1 Content ---\n")
print(docs[0].page_content)

print("\n--- Metadata ---\n")
print(docs[0].metadata)
