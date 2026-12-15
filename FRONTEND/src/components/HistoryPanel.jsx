export default function HistoryPanel({ history, onSelect }) {
  return (
    <div className="bg-[var(--panel)] border border-[var(--border)] backdrop-blur-xl rounded-xl p-4 h-full transition-colors duration-300">
      
      <h3 className="font-semibold text-xl mb-4 text-purple-400 text-[var(--accent)]">
        CLAIM HISTORY
      </h3>

      {history.length === 0 && (
        <p className="text-sm text-[var(--muted)]">
          No claims verified yet
        </p>
      )}

      <div className="space-y-3">
        {history.map((item, i) => (
          <div
            key={i}
            onClick={() => onSelect(item)}
            className="p-3 rounded-lg cursor-pointer transition 
                       bg-[var(--panel)] 
                       hover:opacity-80"
          >
            <p className="text-sm truncate text-[var(--text)]">
              {item.claim}
            </p>
            <p className="text-xs text-[var(--muted)]">
              {item.verdict}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
