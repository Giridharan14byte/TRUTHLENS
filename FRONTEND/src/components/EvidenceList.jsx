export default function EvidenceList({ evidence }) {
  if (!evidence || evidence.length === 0) return null;

  return (
    <div className="mt-6">
      <h3 className="text-purple-400 mb-4 font-semibold text-xl">Evidence Sources</h3>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {evidence.map((item, i) => (
          <a
            key={i}
            href={item.url}
            target="_blank"
            className="p-4 rounded-xl bg-white/5 border border-white/10 backdrop-blur-xl hover:bg-white/10 hover:scale-[1.02] transition shadow-md"
          >
            <p className="text-white font-medium">{item.source}</p>
            <p className="text-xs text-slate-400 mt-1 truncate">
              {item.url}
            </p>
          </a>
        ))}
      </div>
    </div>
  );
}
