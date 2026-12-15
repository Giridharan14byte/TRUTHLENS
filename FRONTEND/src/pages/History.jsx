import { CheckCircle, XCircle, AlertTriangle } from "lucide-react";

export default function History() {
  const logs = [
    {
      text: "ISRO landed Chandrayaan-3",
      result: "TRUE",
      confidence: 92,
      date: "26 Feb 2026",
    },
    {
      text: "5G causes cancer",
      result: "FALSE",
      confidence: 87,
      date: "25 Feb 2026",
    },
    {
      text: "WHO issued travel ban",
      result: "PARTIAL",
      confidence: 64,
      date: "24 Feb 2026",
    },
  ];

  const getVerdictStyle = (result) => {
    switch (result) {
      case "TRUE":
        return {
          color: "text-green-500",
          bg: "bg-green-500/10",
          icon: <CheckCircle size={20} />,
        };
      case "FALSE":
        return {
          color: "text-red-500",
          bg: "bg-red-500/10",
          icon: <XCircle size={20} />,
        };
      default:
        return {
          color: "text-yellow-500",
          bg: "bg-yellow-500/10",
          icon: <AlertTriangle size={20} />,
        };
    }
  };

  return (
    <div className="min-h-screen bg-[var(--bg)] text-[var(--text)] p-6 transition-colors duration-300">
      <div className="max-w-5xl mx-auto space-y-8">

        {/* Header */}
        <div>
          <h2 className="text-4xl font-bold text-purple-400 text-[var(--accent)]">
            VERIFICATION ACTIVITY
          </h2>
          <p className="text-sm opacity-70 mt-1">
            Track previously analyzed claims and AI verdicts
          </p>
        </div>

        {/* History List */}
        <div className="space-y-4">
          {logs.map((log, i) => {
            const style = getVerdictStyle(log.result);

            return (
              <div
                key={i}
                className="group p-5 bg-[var(--panel)] border border-[var(--border)] rounded-2xl 
                           flex justify-between items-center
                           hover:shadow-lg hover:scale-[1.01] transition-all duration-300"
              >
                {/* Left Content */}
                <div className="space-y-1">
                  <p className="font-medium text-lg">
                    {log.text}
                  </p>

                  <div className="flex items-center gap-4 text-sm opacity-70">
                    <span>{log.date}</span>
                    <span>Confidence: {log.confidence}%</span>
                  </div>
                </div>

                {/* Verdict Badge */}
                <div
                  className={`flex items-center gap-2 px-4 py-2 rounded-full ${style.bg} ${style.color} font-semibold`}
                >
                  {style.icon}
                  {log.result}
                </div>
              </div>
            );
          })}
        </div>

        {/* Empty State Example (optional) */}
        {logs.length === 0 && (
          <div className="text-center py-20 opacity-60">
            No verification history yet.
          </div>
        )}

      </div>
    </div>
  );
}