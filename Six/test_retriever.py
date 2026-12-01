from retriever import load_documents
from retriever import retrieve
documents= load_documents()
##print(type(documents))
filename,content =retrieve("Cross-platform")
print(filename)
print()
print(content)
"""for name,text in documents.items():   
    print(name)
    print(text)
    print("-"*40)"""