export default function ExplainabilityPanel({ tokens }) {
  if (!tokens || tokens.length === 0) return null;

  const supportTokens = tokens.filter(t => t.effect === "support");
  const contradictTokens = tokens.filter(t => t.effect === "contradicts");

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-5">

      {/* Header */}
      <div className="flex items-center justify-between">
        <h3 className="text-purple-400 mb-3 font-semibold text-xl">
          SHAP Explainability
        </h3>

        <div className="flex items-center gap-4 text-xs text-slate-400">
          <div className="flex items-center gap-2">
            <span className="w-3 h-3 rounded-full bg-green-500"></span>
            Supports
          </div>
          <div className="flex items-center gap-2">
            <span className="w-3 h-3 rounded-full bg-red-500"></span>
            Contradicts
          </div>
        </div>
      </div>

      {/* Support Tokens */}
      {supportTokens.length > 0 && (
        <div>
          <p className="text-xs text-slate-500 mb-2 uppercase tracking-wider">
            Supporting Signals
          </p>
          <div className="flex flex-wrap gap-2">
            {supportTokens.map((t, i) => (
              <span
                key={`support-${i}`}
                className="px-3 py-1.5 text-xs font-medium rounded-full bg-green-500/10 text-green-400 border border-green-500/20"
              >
                {t.token}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Contradict Tokens */}
      {contradictTokens.length > 0 && (
        <div>
          <p className="text-xs text-slate-500 mb-2 uppercase tracking-wider">
            Contradicting Signals
          </p>
          <div className="flex flex-wrap gap-2">
            {contradictTokens.map((t, i) => (
              <span
                key={`contradict-${i}`}
                className="px-3 py-1.5 text-xs font-medium rounded-full bg-red-500/10 text-red-400 border border-red-500/20"
              >
                {t.token}
              </span>
            ))}
          </div>
        </div>
      )}

    </div>
  );
}