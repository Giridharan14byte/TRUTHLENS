export default function LiveNews({ onSelect }) {
  const news = [
    "WHO declares new COVID emergency",
    "NASA confirms water on Moon",
    "India bans cryptocurrency",
    "AI replaces doctors by 2030",
    "Elon Musk buys OpenAI",
  ];

  return (
    <div className="space-y-3">
      {news.map((n, i) => (
        <div
          key={i}
          onClick={() => onSelect(n)}
          className="cursor-pointer p-3 rounded-lg bg-white/5 hover:bg-purple-500/20 transition"
        >
          📰 {n}
        </div>
      ))}
    </div>
  );
}
