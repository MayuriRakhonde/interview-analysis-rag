from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from config import VECTOR_DIR

print("Loading embedding model once...")

EMBEDDINGS = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Loading vector store once...")

try:
    DB = FAISS.load_local(
        str(VECTOR_DIR),
        EMBEDDINGS,
        allow_dangerous_deserialization=True
    )
    RETRIEVER = DB.as_retriever(search_kwargs={"k": 3})
    print("Retriever loaded successfully")

except Exception as e:
    print("Retriever initialization failed:", e)
    RETRIEVER = None


def retrieve_context(question: str) -> str:
    if RETRIEVER is None:
        print("Retriever unavailable")
        return ""

    try:
        docs = RETRIEVER.invoke(question)
        context = "\n".join(
            [doc.page_content for doc in docs if hasattr(doc, "page_content")]
        )
        return context.strip()

    except Exception as e:
        print("Context retrieval failed:", e)
        return ""