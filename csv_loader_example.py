from langchain_community.document_loaders import CSVLoader
loader = CSVLoader(file_path="Customers.csv")


docs = loader.load()


print("Total documents:", len(docs))



print("\n--- First Row Content ---\n")
print(docs[0].page_content)


print("\n--- Metadata ---\n")
print(docs[0].metadata)
