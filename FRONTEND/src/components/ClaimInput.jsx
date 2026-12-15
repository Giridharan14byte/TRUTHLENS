import { useState } from "react";

export default function ClaimInput({ onSubmit }) {
  const [claim, setClaim] = useState("");
  const [loading, setLoading] = useState(false);

  function handleSubmit() {
    if (!claim.trim()) return;

    setLoading(true);
    setTimeout(() => {
      onSubmit(claim);
      setLoading(false);
    }, 1500); // simulate AI thinking
  }

  return (
    <div className="space-y-3">
      <textarea
        rows="4"
        className="w-full p-4 rounded-xl bg-white/5 border border-white/10 backdrop-blur-xl text-white focus:ring-2 focus:ring-cyan-400 outline-none"
        placeholder="Enter a factual claim..."
        value={claim}
        onChange={(e) => setClaim(e.target.value)}
      />

      <button
        onClick={handleSubmit}
        disabled={loading}
        className="px-6 py-3 rounded-xl bg-gradient-to-r from-purple-500 to-cyan-500 text-black font-semibold hover:scale-105 transition disabled:opacity-50"
      >
        {loading ? "Analyzing…" : "Verify Claim"}
      </button>

      {loading && (
        <div className="w-full h-2 bg-white/10 rounded-full overflow-hidden">
          <div className="h-full w-1/2 bg-cyan-400 animate-pulse"></div>
        </div>
      )}
    </div>
  );
}
