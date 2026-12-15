export default function VerdictBadge({ verdict }) {
  if (!verdict) return null;

  const colors = {
    TRUE: "from-green-400 to-emerald-500",
    FALSE: "from-red-400 to-pink-500",
    PARTIALLY_TRUE: "from-yellow-400 to-orange-500",
  };

  return (
    <div className="mt-4 flex justify-center">
      <div
        className={`px-6 py-3 rounded-full font-bold text-black bg-gradient-to-r ${colors[verdict]} shadow-lg animate-pulse`}
      >
        {verdict}
      </div>
    </div>
  );
}
