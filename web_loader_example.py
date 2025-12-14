from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://python.langchain.com")

docs = loader.load()

print("Total documents:", len(docs))

print("\n--- Web Page Content (First 500 chars) ---\n")
print(docs[0].page_content[:500])

print("\n--- Metadata ---\n")
print(docs[0].metadata)
