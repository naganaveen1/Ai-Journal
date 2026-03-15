export default function EmotionAnalysis({ result }) {
  if (!result) return null;

  return (
    <div className="p-4 border rounded">
      <h2 className="text-xl mb-2">Emotion Analysis</h2>

      <p><b>Emotion:</b> {result.emotion}</p>

      <p><b>Keywords:</b></p>
      <ul>
        {result.keywords?.map((k, i) => (
          <li key={i}>{k}</li>
        ))}
      </ul>

      <p><b>Summary:</b> {result.summary}</p>
    </div>
  );
}