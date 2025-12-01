# retriever/router.py

def is_sql_query(q):
    q = q.lower()
    # Keywords indicating a structured data request
    sql_kws = [
        "average", "avg", "max", "min", "count", "sum", 
        "total", "latest", "last", "recent", "trend", 
        "voltage", "sensor", "reading", "value", "serial", 
        "model", "location", "equipment", "history", "logs", 
        "maintenance record", "when was", "status", "parameter"
    ]
    return any(k in q for k in sql_kws)

def is_vector_query(q):
    q = q.lower()
    # Keywords indicating a text/document request
    vec_kws = [
        "how to", "procedure", "guide", "manual", "sop", 
        "troubleshoot", "fix", "repair", "safety", "policy", 
        "step", "instruction", "document", "standard", "error code",
        "warning", "what is the process", "guideline"
    ]
    return any(k in q for k in vec_kws)

def route(question):
    if is_vector_query(question):
        return "vector"
    if is_sql_query(question):
        return "sql"
    return "general"