import {
  Mail,
  ShieldCheck,
  BarChart3,
  AlertTriangle,
  Activity,
} from "lucide-react";

export default function Profile() {
  const user =
    JSON.parse(localStorage.getItem("user")) || {
      username: "GIRIDHARAN S",
      email: "giri29@truthlens.ai",
    };

  return (
    <div className="min-h-screen bg-[var(--bg)] text-[var(--text)] p-8 transition-colors duration-300">
      <div className="max-w-5xl mx-auto space-y-10">

        {/* Profile Header */}
        <div className="relative bg-[var(--panel)] p-8 rounded-2xl border border-[var(--border)] backdrop-blur-xl flex flex-col md:flex-row items-center md:items-start gap-8">

          {/* Avatar */}
          <div className="relative">
            <div className="w-28 h-28 bg-gradient-to-br from-purple-500 via-pink-500 to-indigo-500 rounded-full flex items-center justify-center text-5xl font-bold text-white shadow-lg">
              {user.username.charAt(0).toUpperCase()}
            </div>

            {/* Active Badge */}
            <div className="absolute bottom-2 right-2 w-6 h-6 bg-green-500 border-4 border-[var(--panel)] rounded-full"></div>
          </div>

          {/* User Info */}
          <div className="text-center md:text-left space-y-2">
            <h2 className="text-3xl font-bold tracking-tight">
              {user.username}
            </h2>

            <div className="flex items-center justify-center md:justify-start gap-2 text-[var(--muted)]">
              <Mail size={16} />
              <span>{user.email}</span>
            </div>

            <div className="inline-flex items-center gap-2 px-4 py-1 rounded-full bg-purple-500/10 text-purple-500 text-sm border border-purple-500/20 mt-2">
              <ShieldCheck size={14} />
              TruthLens AI Researcher
            </div>
          </div>
        </div>

        {/* Stats Section */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">

          <StatCard
            title="Total Claims Verified"
            value="128"
            color="text-purple-500"
            icon={<BarChart3 />}
          />

          <StatCard
            title="Model Accuracy"
            value="92%"
            color="text-green-500"
            icon={<ShieldCheck />}
          />

          <StatCard
            title="Fake News Detected"
            value="42"
            color="text-red-500"
            icon={<AlertTriangle />}
          />

        </div>

        {/* Activity Overview */}
        <div className="bg-[var(--panel)] p-8 rounded-2xl border border-[var(--border)] backdrop-blur-xl">
          <h3 className="text-xl font-semibold text-purple-400 mb-6 flex items-center gap-2 text-[var(--accent)]">
            <Activity size={20} />
            Research Activity Overview
          </h3>

          <div className="space-y-4 text-sm text-[var(--muted)]">
            <p>• Active contributor to multilingual misinformation detection.</p>
            <p>• Uses hybrid ML pipeline with explainability modules.</p>
            <p>• Monitors real-time misinformation trends and analytics.</p>
          </div>
        </div>

      </div>
    </div>
  );
}

/* Reusable Stat Card */
function StatCard({ title, value, color, icon }) {
  return (
    <div className="bg-[var(--panel)] p-6 rounded-2xl border border-[var(--border)] 
                    backdrop-blur-xl hover:scale-[1.02] transition-all duration-300">
      <div className="flex justify-between items-center">
        <p className="text-[var(--muted)] text-sm">{title}</p>
        <div className={color}>{icon}</div>
      </div>
      <p className={`text-4xl font-bold mt-4 ${color}`}>{value}</p>
    </div>
  );
}