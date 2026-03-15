import { useEffect, useState } from "react";
import JournalEditor from "../components/JournalEditor";
import EmotionAnalysis from "../components/EmotionAnalysis";
import JournalList from "../components/JournalList";
import InsightsPanel from "../components/InsightsPanel";

import {
  createJournal,
  getJournals,
  analyzeEmotion,
  getInsights
} from "../services/journalApi";

export default function JournalPage() {
  const userId = "demo-user";

  const [entries, setEntries] = useState([]);
  const [emotionResult, setEmotionResult] = useState(null);
  const [insights, setInsights] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [pageError, setPageError] = useState("");

  const loadData = async () => {
    setIsLoading(true);
    setPageError("");
    try {
      const [entriesRes, insightsRes] = await Promise.all([
        getJournals(userId),
        getInsights(userId)
      ]);
      setEntries(entriesRes.data);
      setInsights(insightsRes.data);
    } catch (err) {
      console.error("Error loading data:", err);
      setPageError("Failed to load journal data. Ensure the backend is running.");
    } finally {
      setIsLoading(false);
    }
  };

  const handleSave = async (data) => {
    setIsLoading(true);
    setPageError("");
    try {
      await createJournal({ ...data, userId });
      await loadData();
    } catch (err) {
      console.error("Error saving journal:", err);
      // Let JournalEditor display this specific error via prop
      throw new Error("Failed to save entry.");
    } finally {
      setIsLoading(false);
    }
  };

  const handleAnalyze = async (text) => {
    setIsLoading(true);
    setPageError("");
    try {
      const res = await analyzeEmotion(text);
      setEmotionResult(res.data);
    } catch (err) {
      console.error("Error analyzing emotion:", err);
      throw new Error("Failed to analyze emotion.");
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  return (
    <div className="max-w-5xl mx-auto p-4">
      <h1 className="text-3xl font-bold mb-6 text-center text-gray-800">ArvyaX AI Journal</h1>

      {pageError && (
        <div className="mb-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded text-center">
          {pageError}
        </div>
      )}

      {isLoading && entries.length === 0 && (
         <div className="text-center text-blue-500 mb-4">Loading data...</div>
      )}

      <JournalEditor
        onSave={async (data) => {
          try { await handleSave(data); return true; } catch (e) { return false; }
        }}
        onAnalyze={async (text) => {
          try { await handleAnalyze(text); return true; } catch (e) { return false; }
        }}
        isLoading={isLoading}
      />

      <EmotionAnalysis result={emotionResult} />

      <JournalList entries={entries} />

      <InsightsPanel insights={insights} />

    </div>
  );
}