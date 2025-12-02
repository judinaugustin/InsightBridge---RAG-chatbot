# Stateless RAG Chatbot for Industrial Equipment Monitoring

A **stateless Retrieval-Augmented Generation (RAG) chatbot** designed for industrial applications, capable of answering both structured sensor queries and procedural/documentation questions using a modern AI stack.

---

## **Features**

* **Structured data queries:** Automatically converts natural language questions into SQL queries for MariaDB to fetch real-time equipment and sensor data.
* **Document-based queries:** Uses Chroma DB to vectorize and search documents like SOPs, troubleshooting guides, and safety manuals.
* **LLM-powered responses:** Generates natural language answers using Llama 3.1 8B Instant via Groq API.
* **Smart query routing:** Routes user questions dynamically to SQL, vector search, or general LLM answer.
* **Industrial data demo:** Populated with equipment info, sensor logs, and maintenance records for realistic demonstrations.

---

## **Tech Stack**

* **Frontend:** React.js
* **Backend:** Python + Flask API
* **Databases:**

  * **MariaDB** (structured equipment and sensor data)
  * **Chroma DB** (vector database for document retrieval)
* **LLM Integration:** Llama 3.1 8B Instant via Groq API
* **Containerization:** Docker (MariaDB container, optional full-stack deployment)
---

## **Architecture Overview**

```
[React Frontend] <---> [Flask API] <---> [SQL (MariaDB)]
                                   |
                                   +--> [Vector Store (Chroma DB)]
                                   |
                                   +--> [LLM (Llama 3.1 via Groq API)]
```

* **Query Routing:**

  * **SQL Path:** For sensor readings, maintenance logs, equipment details.
  * **Vector Path:** For SOPs, troubleshooting guides, and procedural documentation.
  * **General Path:** For questions outside structured or document data.

---

## **Database Schema**

### **Equipment Table**

| Column    | Type         | Description         |
| --------- | ------------ | ------------------- |
| id        | INT PK       | Equipment unique ID |
| serial_no | VARCHAR(64)  | Serial number       |
| name      | VARCHAR(128) | Equipment name      |
| model     | VARCHAR(64)  | Model               |
| location  | VARCHAR(128) | Location            |

### **Documents Table**

| Column  | Type         | Description                     |
| ------- | ------------ | ------------------------------- |
| id      | INT PK       | Document unique ID              |
| title   | VARCHAR(255) | Document title                  |
| content | TEXT         | Document content (SOPs, guides) |

### **Sensor Logs**

| Column       | Type        | Description                   |
| ------------ | ----------- | ----------------------------- |
| id           | INT PK      | Log unique ID                 |
| equipment_id | INT FK      | References `equipment.id`     |
| timestamp    | DATETIME    | Log timestamp                 |
| sensor_type  | VARCHAR(64) | Type of sensor (voltage/temp) |
| value        | DOUBLE      | Sensor reading                |

### **Maintenance Records**

| Column       | Type   | Description               |
| ------------ | ------ | ------------------------- |
| id           | INT PK | Record unique ID          |
| equipment_id | INT FK | References `equipment.id` |
| date         | DATE   | Maintenance date          |
| issue_found  | TEXT   | Problem description       |
| resolution   | TEXT   | Fix applied               |

---

## **Setup Instructions**

### **1. Clone Repository**

```bash
git clone <repo-url>
cd <repo-directory>
```

### **2. Start MariaDB in Docker**

```bash
docker run -d --name mariadb-industrial \
  -e MYSQL_ROOT_PASSWORD=root \
  -e MYSQL_DATABASE=industrial_db \
  -p 3306:3306 mariadb:latest
```

### **3. Initialize Database Schema**

```bash
python scripts/create_schema.py
```

### **4. Populate Demo Data**

```bash
python scripts/populate_documents.py
python scripts/populate_sensor_data.py
```

### **5. Run Backend**

```bash
run api.py
```

### **6. Run Frontend**

```bash
cd frontend(insightbridge-ui here )
npm run build
npm start
```

---

## **Example Queries**

* **SQL/Structured Data:**

  * "What is the latest voltage reading for E-Box Transformer?"
  * "Show me the maintenance history of Main Inverter in Plant B"

* **Vector/Document Data:**

  * "How to troubleshoot inverter overheating?"
  * "Steps for E-Box Transformer maintenance SOP"

---

## **Highlights**

* **Stateless design:** No session memory needed; purely RAG-based retrieval.
* **Industrial focus:** Demo with realistic sensor logs, equipment, and SOPs.
* **Secure SQL handling:** Prevents dangerous SQL operations like DROP, DELETE, UPDATE.
* **End-to-end integration:** Frontend ↔ Backend ↔ Databases ↔ LLM.

---

## **Future Enhancements**

* Real-time sensor stream integration.
* Multi-modal support (images, PDFs for vector search).
* User authentication and access control for industrial deployment.
* Advanced analytics dashboards using the structured sensor logs.

---

## **Author**

* **Judin Augustin** 
* Master’s in AI & Data Science – Technische Hochschule Deggendorf
* B.Tech in AI & Data Science – SJCET, Kerala

---
