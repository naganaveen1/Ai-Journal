export default function InsightsPanel({ insights }) {
  if (!insights) return null;

  return (
    <div className="mt-6 p-4 border rounded">
      <h2 className="text-xl mb-2">Insights</h2>

      <p><b>Total Entries:</b> {insights.totalEntries}</p>

      <p><b>Top Emotion:</b> {insights.topEmotion}</p>

      <p><b>Most Used Ambience:</b> {insights.mostUsedAmbience}</p>

      <p><b>Recent Keywords:</b></p>
      <ul>
        {insights.recentKeywords?.map((k, i) => (
          <li key={i}>{k}</li>
        ))}
      </ul>
    </div>
  );
}