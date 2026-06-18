from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

# ========= STEP 1: Load your PDF ==========
loader = PyPDFLoader("Anxiety-Depression-Student-Workbook.pdf")
pages = loader.load()
print(f"✅ Total pages loaded: {len(pages)}")

# ========= STEP 2: Split into small chunks ==========
text_splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=500,
    chunk_overlap=50
)
documents = text_splitter.split_documents(pages)
print(f"✅ Total chunks created: {len(documents)}")

# ========= STEP 3: Create free HuggingFace Embeddings ==========
embedding = HuggingFaceEmbeddings()  # No API key needed!
db = Chroma.from_documents(documents, embedding)
print("✅ Vector store created successfully!")

# ========= STEP 4: Ask a question from the bot ==========
query = "What should i do if i can't sleep at night?"
docs = db.similarity_search(query)

print("\n💬 Top 3 relevant answers from the workbook:\n")
for i, doc in enumerate(docs[:3]):
    print(f"--- Chunk {i+1} ---\n{doc.page_content}\n")