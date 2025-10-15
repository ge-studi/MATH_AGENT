import React, { useState } from "react";
import QuestionForm from "./components/QuestionForm";
import FeedbackForm from "./components/FeedbackForm";

const API_URL = import.meta.env.VITE_API_URL;

function App() {
  const [answer, setAnswer] = useState("");
  const [question, setQuestion] = useState("");
  const [feedbackSubmitted, setFeedbackSubmitted] = useState(false);

  const askQuestion = async (q) => {
    try {
      const response = await fetch(`${API_URL}/ask`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: q }),
      });
      const data = await response.json();
      setAnswer(data.answer);
      setQuestion(q);
      setFeedbackSubmitted(false);
    } catch (err) {
      setAnswer("Error connecting to backend!");
    }
  };

  const submitFeedback = async (feedback) => {
    try {
      await fetch(`${API_URL}/feedback`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question, feedback }),
      });
      setFeedbackSubmitted(true);
    } catch (err) {
      console.error("Error submitting feedback:", err);
    }
  };

  return (
    <div className="container">
      <h1>📘 Math Agent</h1>
      <QuestionForm onAsk={askQuestion} />

      {answer && (
        <div className="answer-box">
          <strong>Answer:</strong>
          <p>{answer}</p>

          {!feedbackSubmitted ? (
            <FeedbackForm onFeedback={submitFeedback} />
          ) : (
            <p className="feedback-success">✅ Feedback submitted!</p>
          )}
        </div>
      )}
    </div>
  );
}

export default App;
