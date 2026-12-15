import { useTheme } from "../context/ThemeContext";

export default function Topbar() {
  const { theme, toggleTheme } = useTheme();

  return (
    <div className="h-16 backdrop-blur-xl bg-white/5 border-b border-white/10 flex items-center justify-between px-6">

      <h2 className="text-lg text-slate-300">Truth Verification Dashboard</h2>

      <div className="flex items-center gap-4">
        <button
          onClick={toggleTheme}
          className="px-3 py-1 rounded-lg bg-white/10 hover:bg-white/20 transition"
        >
          {theme === "dark" ? "🌙" : "☀️"}
        </button>

        <div className="text-right">
          <p className="text-sm font-semibold">Giridharan</p>
          <p className="text-xs text-green-400">Online</p>
        </div>

        <div className="w-10 h-10 rounded-full bg-purple-600 flex items-center justify-center font-bold">
          G
        </div>
      </div>
    </div>
  );
}
