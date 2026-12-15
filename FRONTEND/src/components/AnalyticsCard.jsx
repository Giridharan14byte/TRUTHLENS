export default function AnalyticsCards() {
  const stats = [
    { label: "Claims Verified", value: "1,248" },
    { label: "True Claims", value: "812" },
    { label: "False Claims", value: "319" },
    { label: "Avg Confidence", value: "91%" },
  ];

  return (
    <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
      {stats.map((s, i) => (
        <div
          key={i}
          className="bg-white/10 backdrop-blur-lg border border-white/20 rounded-xl p-4 shadow-lg hover:scale-[1.03] transition"
        >
          <p className="text-sm text-slate-400">{s.label}</p>
          <p className="text-3xl font-bold text-purple-400">{s.value}</p>
        </div>
      ))}
    </div>
  );
}
