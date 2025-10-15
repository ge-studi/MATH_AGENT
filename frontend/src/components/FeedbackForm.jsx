import React from "react";

function FeedbackForm({ onFeedback }) {
  return (
    <div className="feedback-buttons">
      <button onClick={() => onFeedback("Good")}>👍 Good</button>
      <button onClick={() => onFeedback("Needs Improvement")}>⚙️ Needs Improvement</button>
    </div>
  );
}

export default FeedbackForm;
