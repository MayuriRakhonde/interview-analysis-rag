from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from config import KB_DIR, VECTOR_DIR

def _vector_store_exists() -> bool:
    try:
        return (VECTOR_DIR / "index.faiss").exists() and (VECTOR_DIR / "index.pkl").exists()
    except Exception as e:
        print("Vector store existence check failed:", e)
        return False

def build_vector_store(force_rebuild: bool = False) -> bool:
    try:
        VECTOR_DIR.mkdir(parents=True, exist_ok=True)

        if _vector_store_exists() and not force_rebuild:
            print("Vector store already exists. Skipping rebuild.")
            return True

        pdf_files = list(KB_DIR.glob("*.pdf"))
        if not pdf_files:
            print(f"No PDF files found in knowledge base folder: {KB_DIR}")
            return False

        docs = []
        for pdf in pdf_files:
            try:
                print(f"Loading PDF: {pdf.name}")
                loader = PyPDFLoader(str(pdf))
                docs.extend(loader.load())
            except Exception as e:
                print(f"Failed to load PDF {pdf.name}: {e}")

        if not docs:
            print("No documents loaded from PDFs.")
            return False

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        chunks = splitter.split_documents(docs)

        if not chunks:
            print("No chunks created from KB documents.")
            return False

        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        db = FAISS.from_documents(chunks, embeddings)
        db.save_local(str(VECTOR_DIR))

        print("Vector store created")
        return True

    except Exception as e:
        print("Vector DB error:", e)
        return False