import { useNavigate } from "react-router-dom";
import { useState } from "react";

export default function Login() {
  const navigate = useNavigate();

  const [email, setEmail] = useState("");
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  return (
    <div className="relative min-h-screen flex items-center justify-center overflow-hidden bg-gradient-to-br from-slate-950 via-slate-900 to-black">

      {/* Animated Background Glow */}
      <div className="absolute w-[500px] h-[500px] bg-purple-600/20 rounded-full blur-[120px] top-[-100px] left-[-100px] animate-pulse" />
      <div className="absolute w-[400px] h-[400px] bg-pink-500/20 rounded-full blur-[100px] bottom-[-100px] right-[-100px] animate-pulse" />

      {/* Login Card */}
      <div className="relative z-10 w-[490px] p-8 rounded-2xl bg-white/5 backdrop-blur-2xl border border-white/10 shadow-2xl transition-all duration-500 hover:shadow-purple-500/20">

        {/* Logo / Title */}
        <div className="text-center mb-8">
          <h2 className="text-4xl font-extrabold bg-gradient-to-r from-purple-400 to-pink-500 bg-clip-text text-transparent">
            TRUTHLENS
          </h2>
          <p className="text-slate-400 text-sm mt-2">
            An Explainable AI Framework for Online Content Credibility Analysis
          </p>
        </div>

        {/* Input Fields */}
        <div className="space-y-5">

          <div className="relative">
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder=" "
              className="peer w-full p-3 bg-black/30 border border-white/10 rounded-xl text-white focus:outline-none focus:ring-2 focus:ring-purple-500 transition"
            />
            <label className="absolute left-3 top-3 text-slate-400 text-sm transition-all peer-placeholder-shown:top-3 peer-placeholder-shown:text-sm peer-focus:-top-2 peer-focus:text-xs peer-focus:text-purple-400 bg-black px-1 rounded">
              EMAIL
            </label>
          </div>

          <div className="relative">
            <input
              type="text"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              placeholder=" "
              className="peer w-full p-3 bg-black/30 border border-white/10 rounded-xl text-white focus:outline-none focus:ring-2 focus:ring-purple-500 transition"
            />
            <label className="absolute left-3 top-3 text-slate-400 text-sm transition-all peer-placeholder-shown:top-3 peer-placeholder-shown:text-sm peer-focus:-top-2 peer-focus:text-xs peer-focus:text-purple-400 bg-black px-1 rounded">
              USERNAME
            </label>
          </div>

          <div className="relative">
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder=" "
              className="peer w-full p-3 bg-black/30 border border-white/10 rounded-xl text-white focus:outline-none focus:ring-2 focus:ring-purple-500 transition"
            />
            <label className="absolute left-3 top-3 text-slate-400 text-sm transition-all peer-placeholder-shown:top-3 peer-placeholder-shown:text-sm peer-focus:-top-2 peer-focus:text-xs peer-focus:text-purple-400 bg-black px-1 rounded">
              PASSWORD
            </label>
          </div>

        </div>

        {/* Login Button */}
        <button
          onClick={() => navigate("/dashboard")}
          className="w-full mt-8 py-3 rounded-xl font-semibold bg-gradient-to-r from-purple-600 to-pink-500 hover:scale-[1.02] hover:shadow-lg hover:shadow-purple-500/30 transition-all duration-300 text-white"
        >
          LOGIN
        </button>

        {/* Footer */}
        <p className="text-center text-xs text-slate-500 mt-6">
          Powered by AI • TruthLens © 2026
        </p>

      </div>
    </div>
  );
}