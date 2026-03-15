import axios from "axios";

const API = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://127.0.0.1:8000/api"
});

export const createJournal = (data) => API.post("/journal", data);

export const getJournals = (userId) =>
  API.get(`/journal/${userId}`);

export const analyzeEmotion = (text) =>
  API.post("/journal/analyze", { text });

export const getInsights = (userId) =>
  API.get(`/journal/insights/${userId}`);