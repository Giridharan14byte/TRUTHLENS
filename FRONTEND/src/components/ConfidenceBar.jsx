export default function ConfidenceBar({ confidence }) {
  if (!confidence) return null;

  return (
    <div className="mt-4">
      <p className="text-xl font-semibold mb-3 text-purple-400">
        Confidence Score : {(confidence * 100).toFixed(1)}%
      </p>

      <div className="w-full h-3 bg-white/10 rounded-full overflow-hidden">
        <div
          className="h-full bg-gradient-to-r from-cyan-400 to-purple-500 transition-all duration-1000"
          style={{ width: `${confidence * 100}%` }}
        ></div>
      </div>
    </div>
  );
}
