import React, { useState } from "react";

function QuestionForm({ onAsk }) {
  const [input, setInput] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (input.trim()) {
      onAsk(input);
      setInput("");
    }
  };

  return (
    <form onSubmit={handleSubmit} className="form">
      <input
        type="text"
        placeholder="Ask your math question..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
      />
      <button type="submit">Ask</button>
    </form>
  );
}

export default QuestionForm;
