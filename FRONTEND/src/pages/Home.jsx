import { useState, useEffect } from "react";
import { analyzeClaim, getHistory } from "../services/api";
import ClaimInput from "../components/ClaimInput";
import VerdictBadge from "../components/VerdictBadge";
import EvidenceList from "../components/EvidenceList";
import SummaryCard from "../components/SummaryCard";
import HistoryPanel from "../components/HistoryPanel";
import ConfidenceBar from "../components/ConfidenceBar";
import ExplainabilityPanel from "../components/ExplainabilityPanel";


export default function Home() {
  const [data, setData] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  async function handleVerify(claim) {
  if (!claim) return;

  setLoading(true);

  try {
    const response = await fetch("http://127.0.0.1:8000/analyze", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        text: claim,
        user_id: "demo", // optional
      }),
    });

    const result = await response.json();

    // Backend wraps actual result inside "response"
    const dataFromBackend = result.response;

    const formattedResult = {
  claim: dataFromBackend.input_text,
  verdict: dataFromBackend.final_verdict,
  confidence: (dataFromBackend.confidence_score / 100).toFixed(2),

  summary: [
  dataFromBackend.evidence_verdict?.evidence_grounded_summary,
  dataFromBackend.summary,
]
  .filter(Boolean)
  .join("\n\n"),

  evidence: (dataFromBackend.evidence || []).map((e) => ({
    source: e.title,
    url: e.url,
  })),

  tokens:
    dataFromBackend.explainability?.tokens?.map((t) => ({
      token: t.token,
      effect:
        t.effect === "supports"
          ? "support"
          : "contradicts",
    })) || [],
};

    setData(formattedResult);
    setHistory((prev) => [formattedResult, ...prev]);

  } catch (error) {
    console.error("Verification failed:", error);
    alert("Backend error. Check server.");
  }

  setLoading(false);
}

  // 🔥 Auto verify when coming from dashboard
  useEffect(() => {
  async function fetchHistory() {
    try {
      const res = await fetch("http://127.0.0.1:8000/history/{demo}");
      const data = await res.json();

      const formatted = data.map((item) => ({
        claim: item.input_text,
        verdict: item.final_verdict,
        confidence: (item.confidence_score / 100).toFixed(2),
        summary: [
  item.evidence_verdict?.evidence_grounded_summary,
  item.summary,
]
  .filter(Boolean)
  .join("\n\n"),
  
        evidence: item.evidence.map((e) => ({
          source: e.title,
          url: e.url,
        })),
        tokens: item.explainability?.tokens || [],
      }));

      setHistory(formatted);
    } catch (err) {
      console.error("History fetch failed", err);
    }
  }

  fetchHistory();
}, []);
  
  return (
  <div className="min-h-screen bg-[var(--bg)] text-[var(--text)] p-6 transition-colors duration-300">
    
    <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
      
      {/* History Sidebar */}
      <div className="md:col-span-1">
        <HistoryPanel history={history} onSelect={setData} />
      </div>

      {/* Main Content */}
      <div className="md:col-span-3 space-y-6">
        <ClaimInput onSubmit={handleVerify} loading={loading} />

        {data && (
          <>
            <VerdictBadge verdict={data.verdict} />
            <ConfidenceBar confidence={data.confidence} />
            <SummaryCard summary={data.summary} />
            <EvidenceList evidence={data.evidence} />
            <ExplainabilityPanel tokens={data.tokens} />
          </>
        )}
      </div>

    </div>
  </div>
);
}