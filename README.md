# 🧮 Math Routing Agent – Agentic Math Assistant

An AI-powered Math Assistant built with **FastAPI, React, and SymPy** that intelligently routes user queries to different solving mechanisms.

The system first attempts to solve mathematical expressions using symbolic computation with **SymPy**. If a direct solution is not possible, it falls back to **web search using SerpAPI**, providing relevant educational information. The application also supports a **human feedback loop** to improve future responses and user experience.

---

## 🚀 Features

* **Symbolic Math Solving with SymPy**

  * Solve algebraic equations
  * Compute derivatives
  * Compute integrals

* **Smart Query Routing**

  * Uses symbolic computation for mathematical problems
  * Falls back to web search when a direct solution is unavailable

* **Human-in-the-Loop Feedback**

  * Collects user feedback on generated responses
  * Enables future improvements and fine-tuning

* **FastAPI Backend**

  * Lightweight and scalable REST API

* **React Frontend**

  * Simple and interactive user interface

* **Deployable on Render & Netlify**

  * Backend hosted on Render
  * Frontend hosted on Netlify

---

## 📁 Project Structure

```text
math-routing-agent/

├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── utils.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── rag_service.py
│   │   └── feedback_service.py
│   │
│   └── models/
│       ├── __init__.py
│       ├── question.py
│       └── feedback.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── QuestionForm.jsx
│   │   │   └── FeedbackForm.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   └── package.json
│
└── README.md
```

---

# ⚙️ Backend Setup

## 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/math-routing-agent.git

cd math-routing-agent/backend
```

---

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Git Bash

```bash
source venv/Scripts/activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file inside the `backend` directory:

```env
SERPER_API_KEY=your_api_key_here
```

---

## 5. Run the Backend Server

```bash
uvicorn main:app --reload
```

If `uvicorn` is not found:

```bash
python -m uvicorn main:app --reload
```

The API documentation will be available at:

```text
http://127.0.0.1:8000/docs
```

---

# ⚛️ Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend runs at:

```text
http://localhost:5173
```

---

# 💡 API Endpoints

## POST `/ask`

Submit a mathematical question.

### Request

```json
{
    "question": "What is the derivative of x + 1?"
}
```

### Response

```json
{
    "answer": "The derivative is: 1"
}
```

---

## POST `/feedback`

Submit feedback for a generated response.

### Request

```json
{
    "question": "What is the derivative of x + 1?",
    "feedback": "Good explanation"
}
```

### Response

```json
{
    "message": "Feedback received successfully."
}
```

---

# 🔄 System Workflow

```text
User
  │
  ▼
React Frontend
  │
  ▼
FastAPI API (/ask)
  │
  ▼
Math Routing Service
  │
  ├──► SymPy Solver
  │       ├── Algebra
  │       ├── Derivatives
  │       └── Integrals
  │
  └──► Web Search Fallback
          (SerpAPI)
  │
  ▼
Response Generation
  │
  ▼
Human Feedback Collection
```

---

# 🧪 Example Queries

| Question                              | Expected Output     |
| ------------------------------------- | ------------------- |
| `solve x+5=15`                        | `x = 10`            |
| `derivative of x^2`                   | `2*x`               |
| `what is the derivative of x^3 + 2*x` | `3*x**2 + 2`        |
| `integral of x+1`                     | `x**2/2 + x + C`    |
| `integrate sin(x)`                    | `-cos(x) + C`       |
| `Who invented calculus?`              | Web search response |

---

# 🧠 Human-in-the-Loop Feedback

The application allows users to provide feedback on generated answers.

This feedback can be used to:

* Improve response quality
* Analyze user interactions
* Support future model enhancements
* Extend learning capabilities

---

# 🛠️ Tech Stack

| Component              | Technology      |
| ---------------------- | --------------- |
| Backend                | FastAPI         |
| Frontend               | React (Vite)    |
| Symbolic Mathematics   | SymPy           |
| Web Search             | SerpAPI         |
| Environment Management | python-dotenv   |
| Deployment             | Render, Netlify |

---

# 🌐 Live Demo

### Backend (Render)

https://math-agent-oao3.onrender.com

### Frontend (Netlify)

https://math-agent.netlify.app/

---

# 🤝 Contributing

Contributions are welcome!

Feel free to:

* Fork the repository
* Open issues
* Submit pull requests
* Suggest new features or improvements

If you find a bug or have an idea to enhance the project, feel free to contribute.
