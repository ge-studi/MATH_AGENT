Math Routing Agent – Agentic RAG System

An Agentic-RAG powered Math Professor built using FastAPI, SymPy, and MCP-based Web Search.
It receives a math question, retrieves relevant knowledge from a vector database (RAG), and if not found, performs a Model Context Protocol (MCP) web search.
The system then generates a step-by-step solution, applies guardrails, and supports human feedback for continuous improvement.

🚀 Features

RAG (Retrieval Augmented Generation) using local knowledge base (Qdrant)
MCP Web Search fallback via SerpAPI / Tavily
Symbolic Solver using SymPy for accurate math reasoning
Input/Output Guardrails (AI Gateway) to ensure safety & focus on education
Human-in-the-Loop Feedback Layer – collects and learns from user input
FastAPI Backend + React Frontend
Easily Deployable on Render 

📁 Project Structure
backend/

├── main.py

├── requirements.txt

├── .env

├── api/

│   ├── __init__.py

│   ├── routes.py

│   └── utils.py

├── services/

│   ├── __init__.py

│   ├── rag_service.py

│   └── feedback_service.py

├── models/

│   ├── __init__.py

│   ├── question.py

│   └── feedback.py

└── __pycache__/        # (auto-generated)

├── frontend/

│   ├── src/

│   │   ├── components/

│   │   │   ├── QuestionForm.jsx

│   │   │   └── FeedbackForm.jsx

│   │   ├── App.jsx

│   │   └── index.js

│   ├── public/

│   └── package.json
│
└── README.md

⚙️ Installation & Setup
Clone Repository
   
git clone https://github.com/<your-username>/math-routing-agent.git

cd math-routing-agent/backend

Create & Activate Virtual Environment
  
python -m venv venv

# Activate (Windows)

venv\Scripts\activate

# or Mac/Linux

source venv/bin/activate

Install Dependencies

pip install -r requirements.txt

Add Environment Variables

Create a .env file in /backend directory:

SERPER_API_KEY=your_serper_api_key_here


Run the Backend Server

uvicorn main:app --reload


Now open the docs:
👉 http://127.0.0.1:8000/docs

💡 API Endpoints

🔹 POST /ask

Description: Ask a math question → returns a step-by-step answer.

Request Body:

{
  "question": "What is derivative of x + 1?"
}


Response:

{
  "answer": "The derivative of x + 1 is 1."
}

🔹 POST /feedback

Description: Submit human feedback for a question.
Request Body:

{
  "question": "What is derivative of x + 1?",
  "feedback": "Good explanation"
}


Response:

{
  "message": "Feedback received successfully."
}

System Flow (High-Level Architecture)

+-------------------+
|   User / Frontend |
+---------+---------+
          |
          v
+---------------------+
| FastAPI Router (/ask)|
+---------+-----------+
          |
          v
+----------------------+
|   RAG Service Layer  |
| (Knowledge Base + AI)|
+---------+------------+
          |
     (if not found)
          |
          v
+----------------------+
|   MCP Web Search     |
|  (SerpAPI / Tavily)  |
+---------+------------+
          |
          v
+----------------------+
|  Human Feedback Loop |
|  (DSPy / Logs)       |
+----------------------+

🧾 Example Queries
Example Question	Expected Answer

What is derivative of x + 1?	1

Integration of x+1	x²/2 + x + C

Solve 2x + 3 = 7	x = 2

Find the area under y = x² from 0 to 2	8/3

🧩 Human-in-the-Loop Learning

The system records user feedback and uses it to:

Improve responses over time

Update vector embeddings in Qdrant

Frontend Setup (React)
Navigate to Frontend
cd frontend

Install Dependencies
npm install

Run Development Server
npm run dev


Frontend runs at 👉 http://localhost:5173

🧰 Tech Stack

Component	Tool/Library

Backend Framework	FastAPI

Symbolic Math	SymPy

Web Search	SerpAPI / MCP

Vector Store	Qdrant

Feedback & HITL	Custom Feedback Layer / DSPy

Backend deployed on render : https://math-agent-oao3.onrender.com

Frontend deployed on netlify : https://math-agent.netlify.app/



🧑‍💻 Contributing

Feel free to fork, open issues, or submit PRs for improvements.
