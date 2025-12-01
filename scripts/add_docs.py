from database.vector_store import add_document, get_collection
from database.maria import run_sql  # your current maria.py

def fetch_documents_from_db():
    sql = "SELECT id, content, title FROM documents"  # adjust table/columns as needed
    cols, rows = run_sql(sql)  # <-- no fetch=True needed
    docs = []
    for row in rows:
        doc_id = str(row["id"])
        text = row["content"]
        metadata = {"source": "db", "title": row["title"]}
        docs.append((doc_id, text, metadata))
    return docs

def populate_vector_store():
    docs = fetch_documents_from_db()
    collection = get_collection()  # ensures collection exists
    for doc_id, text, metadata in docs:
        try:
            add_document(doc_id, text, metadata)
            print(f"Added document: {doc_id}")
        except Exception as e:
            print(f"Failed to add {doc_id}: {e}")

if __name__ == "__main__":
    populate_vector_store()
    print("All documents added to vector store.")
