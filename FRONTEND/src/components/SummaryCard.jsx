

export default function SummaryCard({ summary }) {
  if (!summary) return null;

  return (
    
    <div className="mt-8 p-6 rounded-2xl bg-white/10 backdrop-blur-xl border border-white/20 shadow-xl animate-fade-in">
      <h3 className="text-xl font-semibold mb-3 text-purple-400">
        Summary
      </h3>
      <p className="text-gray-200 leading-relaxed">{summary}</p>
    </div>
    
  );
}