export default function JournalCard({ entry }) {
  return (
    <div className="border p-3 rounded">
      <p className="text-sm text-gray-500">
        {new Date(entry.created_at).toLocaleDateString()}
      </p>

      <p><b>Ambience:</b> {entry.ambience}</p>

      <p className="mt-2">{entry.text}</p>
    </div>
  );
}