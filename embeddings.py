from processing import return_fun
from upload import load


txt=return_fun()
# print(txt)

#chunks
from langchain.text_splitter import RecursiveCharacterTextSplitter
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = splitter.split_documents(txt)

print(chunks[0])
