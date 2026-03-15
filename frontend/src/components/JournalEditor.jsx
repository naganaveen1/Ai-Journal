import { useState } from "react";

export default function JournalEditor({ onSave, onAnalyze, isLoading, error: parentError }) {
  const [text, setText] = useState("");
  const [ambience, setAmbience] = useState("forest");
  const [localError, setLocalError] = useState("");

  const handleSave = () => {
    if (text.trim().length < 5) {
      setLocalError("Journal entry must be at least 5 characters long.");
      return;
    }
    setLocalError("");
    onSave({ text, ambience });
    setText("");
  };

  const handleAnalyze = () => {
    if (text.trim().length === 0) {
      setLocalError("Please write something to analyze.");
      return;
    }
    setLocalError("");
    onAnalyze(text);
  };

  const displayError = localError || parentError;

  return (
    <div className="p-4 border rounded relative">
      <h2 className="text-xl mb-2">Write Journal Entry</h2>
      
      {displayError && (
        <div className="mb-4 p-2 bg-red-100 text-red-700 border border-red-300 rounded">
          {displayError}
        </div>
      )}

      <select
        className="border p-2 mb-2"
        value={ambience}
        onChange={(e) => setAmbience(e.target.value)}
      >
        <option value="forest">Forest</option>
        <option value="ocean">Ocean</option>
        <option value="mountain">Mountain</option>
      </select>

      <textarea
        className="w-full border p-2 mb-2"
        rows="6"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <div className="flex gap-2">
        <button
          onClick={handleSave}
          disabled={isLoading || !text.trim()}
          className="bg-blue-500 text-white px-4 py-2 rounded focus:outline-none hover:bg-blue-600 disabled:bg-blue-300 transition-colors"
        >
          {isLoading ? "Saving..." : "Save Entry"}
        </button>

        <button
          onClick={handleAnalyze}
          disabled={isLoading || !text.trim()}
          className="bg-green-500 text-white px-4 py-2 rounded focus:outline-none hover:bg-green-600 disabled:bg-gray-400 transition-colors"
        >
          Analyze Emotion
        </button>
      </div>
    </div>
  );
}