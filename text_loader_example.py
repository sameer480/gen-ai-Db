from langchain_community.document_loaders import TextLoader

from dotenv import load_dotenv
load_dotenv()
loader = TextLoader("notes.txt")
docs = loader.load()
print("Page Content:\n")
print(docs[0].page_content)

print("\nMetadata:\n")
print(docs[0].metadata)
