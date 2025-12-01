# api.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from retriever.rag import rag_answer # Imports your core RAG function
import os

app = Flask(__name__)
# Enable CORS so the React app (on port 3000) can talk to this API (on port 5000)
CORS(app)

@app.route('/api/chat', methods=['POST'])
def chat_endpoint():
    try:
        data = request.get_json()
        question = data.get('question')
        
        if not question:
            return jsonify({'error': 'No question provided'}), 400

        print(f"\n[API] Received question: {question}")
        
        # --- EXECUTE STATELESS RAG LOGIC ---
        # Calls the rag_answer function with only the current question.
        final_answer = rag_answer(question)

        return jsonify({
            'answer': final_answer,
            'source': 'InsightBridge RAG'
        })

    except Exception as e:
        print(f"API Error: {e}")
        return jsonify({'error': f'Internal Server Error: {e}'}), 500

if __name__ == '__main__':
    # Runs the Flask server on port 5000
    app.run(debug=True, port=5000)