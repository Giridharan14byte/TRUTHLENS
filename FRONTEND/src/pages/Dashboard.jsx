import GlassCard from "../components/GlassCard";
import TruthChart from "../components/TruthChart";
import { useNavigate } from "react-router-dom";
import {
  Activity,
  ShieldCheck,
  AlertTriangle,
  Globe,
  Brain,
  Zap,
  BarChart3,
} from "lucide-react";

export default function Dashboard() {
  const navigate = useNavigate();

  const fakeNews = [
    "WHO confirms new COVID strain deadlier than Delta",
    "India bans UPI from March 2026",
    "NASA detects alien signal near Moon",
    "5G towers causing brain cancer",
    "Chandrayaan-4 mission cancelled",
  ];

  const activity = [
    { text: "ISRO successfully landed Chandrayaan-3", status: "true" },
    { text: "Elon Musk bought Google", status: "false" },
    { text: "WHO issued global travel ban", status: "partial" },
    { text: "New COVID variant spreads in Asia", status: "partial" },
    { text: "India becomes 3rd largest economy", status: "true" },
  ];

  function verifyNow(text) {
    localStorage.setItem("autoClaim", text);
    navigate("/verify");
  }

  return (
    <div className="min-h-screen bg-[var(--bg)] text-[var(--text)] p-8 space-y-12 transition-colors duration-300">

      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-4xl font-bold tracking-tight text-purple-400 text-[var(--accent)]">
            TRUTHLENS INTELLIGENCE CENTER
          </h1>
          <p className="text-[var(--muted)] mt-2">
            AI-powered global misinformation monitoring & verification
          </p>
        </div>

        <div className="flex items-center gap-2 px-4 py-2 rounded-full bg-green-500/10 border border-green-500/30 text-green-500 text-sm">
          <Activity size={16} />
          System Operational
        </div>
      </div>

      {/* Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <GlassCard className="hover:scale-[1.02] transition-all">
          <div className="flex items-center justify-between">
            <p className="text-[var(--muted)]">Model Accuracy</p>
            <ShieldCheck className="text-purple-500" />
          </div>
          <p className="text-5xl font-bold text-purple-500 mt-4">92.4%</p>
        </GlassCard>

        <GlassCard className="hover:scale-[1.02] transition-all">
          <div className="flex items-center justify-between">
            <p className="text-[var(--muted)]">Claims Verified</p>
            <Globe className="text-green-500" />
          </div>
          <p className="text-5xl font-bold text-green-500 mt-4">1,248</p>
        </GlassCard>

        <GlassCard className="hover:scale-[1.02] transition-all">
          <div className="flex items-center justify-between">
            <p className="text-[var(--muted)]">Fake News Detected</p>
            <AlertTriangle className="text-red-500" />
          </div>
          <p className="text-5xl font-bold text-red-500 mt-4">319</p>
        </GlassCard>
      </div>

      {/* Trends */}
      <GlassCard>
        <h3 className="text-xl font-semibold text-purple-400 mb-6 flex items-center gap-2 text-[var(--accent)]">
          <BarChart3 size={20} />
          Global Verification Trends
        </h3>
        <TruthChart />
      </GlassCard>

      {/* Live Radar */}
      <GlassCard>
        <h3 className="text-xl font-semibold  text-red-500 mb-6 flex items-center gap-2">
          <AlertTriangle size={20} />
          Live Misinformation Radar
        </h3>

        <div className="space-y-3">
          {fakeNews.map((item, i) => (
            <div
              key={i}
              onClick={() => verifyNow(item)}
              className="cursor-pointer p-4 rounded-xl border border-red-400/20 
                         bg-red-500/5 hover:bg-red-500/15 
                         hover:translate-x-1 transition-all duration-300"
            >
              {item}
            </div>
          ))}
        </div>
      </GlassCard>

      {/* Activity + Capabilities */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

        {/* Activity */}
        <GlassCard>
          <h3 className="text-xl font-semibold text-purple-400 mb-6 text-[var(--accent)]">
            Live Verification Activity
          </h3>

          <div className="space-y-4">
            {activity.map((a, i) => (
              <div
                key={i}
                className="flex justify-between items-center p-4 rounded-xl 
                           bg-[var(--panel)] border border-[var(--border)]"
              >
                <span className="text-sm">{a.text}</span>

                <span
                  className={
                    a.status === "true"
                      ? "text-green-500 font-semibold"
                      : a.status === "false"
                      ? "text-red-500 font-semibold"
                      : "text-yellow-500 font-semibold"
                  }
                >
                  {a.status.toUpperCase()}
                </span>
              </div>
            ))}
          </div>
        </GlassCard>

        {/* Capabilities */}
        <GlassCard>
          <h3 className="text-xl font-semibold text-purple-400 mb-6 text-[var(--accent)]">
            TruthLens Capabilities
          </h3>

          <div className="space-y-4">
            <Feature icon={<Brain size={18} />} text="Explainable AI" />
            <Feature icon={<Globe size={18} />} text="Multilingual Verification" />
            <Feature icon={<Zap size={18} />} text="Real-time Analysis" />
            <Feature icon={<ShieldCheck size={18} />} text="Multi-source Evidence" />
            <Feature icon={<BarChart3 size={18} />} text="Misinformation Monitoring" />
          </div>
        </GlassCard>

      </div>
    </div>
  );
}

/* Feature Row */
function Feature({ icon, text }) {
  return (
    <div className="flex items-center gap-3 p-3 rounded-lg 
                    bg-[var(--panel)] border border-[var(--border)]
                    hover:bg-[var(--panel)]/70 transition-all">
      <div className="text-[var(--accent)]">{icon}</div>
      <span>{text}</span>
    </div>
  );
}