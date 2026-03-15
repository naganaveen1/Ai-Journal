import JournalCard from "./JournalCard";

export default function JournalList({ entries }) {
  return (
    <div className="mt-6">
      <h2 className="text-xl mb-2">Previous Entries</h2>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {entries.map((e) => (
          <JournalCard key={e._id} entry={e} />
        ))}
      </div>
    </div>
  );
}