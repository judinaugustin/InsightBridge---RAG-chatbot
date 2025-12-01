# retriever/rag.py
import re
from retriever.router import route
from llm.groq_client import llm_chat
from database.maria import run_sql, get_schema_string
from database.vector_store import search

def clean_sql_output(text):
    """Strips markdown code blocks (```sql ... ```) from LLM response."""
    match = re.search(r"```sql\s*(.*?)\s*```", text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return text.strip()

def generate_sql_from_nl(question):
    schema = get_schema_string()
    
    prompt = f"""
    You are a MariaDB SQL expert. Convert the user question into a SQL query.
    
    Database Schema:
    {schema}
    
    Rules:
    1. Return ONLY the SQL query. No explanation.
    2. Do NOT use Markdown formatting.
    3. Do NOT generate DROP, DELETE, INSERT, UPDATE queries.
    4. If asking for "latest" or "last", use ORDER BY timestamp DESC LIMIT 1.
    
    Question: {question}
    """
    raw = llm_chat(prompt)
    return clean_sql_output(raw)

def rag_answer(question):
    path = route(question)
    print(f"\n[System] Routing to: {path.upper()}...")

    # --- SQL PATH ---
    if path == "sql":
        sql = generate_sql_from_nl(question)
        print(f"[System] SQL Generated: {sql}")

        # Safety Check
        forbidden = ["drop", "delete", "update", "insert", "alter"]
        if any(f in sql.lower() for f in forbidden):
            return "Blocked unsafe SQL query."

        cols, rows = run_sql(sql)
        
        if not rows:
            return "Database query returned no results."

        # Summarize data for LLM
        data_context = str(rows[:20]) # Limit rows to avoid token overflow
        
        final_prompt = f"""
        User Question: {question}
        SQL Executed: {sql}
        
        Data Retrieved:
        {data_context}
        
        Analyze the data and answer the question in natural language.
        """
        return llm_chat(final_prompt)

    # --- VECTOR PATH ---
    elif path == "vector":
        print("[System] Searching Knowledge Base...")
        results = search(question, k=3)
        
        if not results['documents'] or not results['documents'][0]:
            return "No relevant documents found in the knowledge base."

        docs = results['documents'][0]
        metas = results['metadatas'][0]
        
        context_str = ""
        for i, doc in enumerate(docs):
            source = metas[i].get('title', 'Unknown')
            context_str += f"\n--- Document ({source}) ---\n{doc}\n"

        prompt = f"""
        Answer the question using ONLY the context below.
        
        Context:
        {context_str}
        
        Question: {question}
        """
        return llm_chat(prompt)

    # --- GENERAL PATH ---
    else:
        return llm_chat(question)