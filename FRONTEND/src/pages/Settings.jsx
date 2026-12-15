import { useTheme } from "../context/ThemeContext";
import GlassCard from "../components/GlassCard";
import {
  Sun,
  Moon,
  Bell,
  Shield,
  Database,
  User,
  Settings as SettingsIcon,
} from "lucide-react";

export default function Settings() {
  const { theme, toggleTheme } = useTheme();

  return (
    <div className="min-h-screen bg-[var(--bg)] text-[var(--text)] p-10 space-y-10 transition-colors duration-300">

      {/* Header */}
      
        <div>
          <h1 className="text-4xl font-bold text-purple-400">USER PREFERENCES</h1>
          <p className="text-sm opacity-70">
            Manage your TruthLens preferences and system behavior
          </p>
        </div>
      

      <div className="space-y-6 max-w-4xl">

        {/* Appearance */}
        <GlassCard className="hover:scale-[1.01] transition-all">
          <div className="flex justify-between items-center">
            <div className="flex items-center gap-4">
              <div className="p-3 rounded-xl bg-purple-500/10 text-purple-500">
                {theme === "dark" ? <Moon size={20} /> : <Sun size={20} />}
              </div>
              <div>
                <h2 className="font-semibold text-lg">Appearance</h2>
                <p className="text-sm opacity-70">
                  Switch between Dark and Light mode
                </p>
              </div>
            </div>

            <button
              onClick={toggleTheme}
              className="relative inline-flex items-center w-14 h-7 bg-gray-300 dark:bg-purple-600 rounded-full transition"
            >
              <span
                className={`absolute left-1 top-1 w-5 h-5 bg-white rounded-full transition-transform ${
                  theme === "dark" ? "translate-x-7" : ""
                }`}
              />
            </button>
          </div>
        </GlassCard>

        {/* Account Section */}
        <h2 className="text-sm uppercase tracking-widest opacity-50 mt-8">
          Account
        </h2>

        {/* Profile */}
        <GlassCard className="hover:scale-[1.01] transition-all">
          <div className="flex justify-between items-center">
            <div className="flex items-center gap-4">
              <div className="p-3 rounded-xl bg-blue-500/10 text-blue-500">
                <User size={20} />
              </div>
              <div>
                <h2 className="font-semibold">Profile</h2>
                <p className="text-sm opacity-70">
                  Manage personal information
                </p>
              </div>
            </div>

            <button className="px-5 py-2 rounded-xl bg-blue-500/10 text-blue-500 hover:bg-blue-500/20 transition">
              Edit
            </button>
          </div>
        </GlassCard>

        {/* Notifications */}
        <GlassCard className="hover:scale-[1.01] transition-all">
          <div className="flex justify-between items-center">
            <div className="flex items-center gap-4">
              <div className="p-3 rounded-xl bg-yellow-500/10 text-yellow-500">
                <Bell size={20} />
              </div>
              <div>
                <h2 className="font-semibold">Notifications</h2>
                <p className="text-sm opacity-70">
                  Claim verification alerts & updates
                </p>
              </div>
            </div>

            <ToggleSwitch defaultChecked />
          </div>
        </GlassCard>

        {/* Security Section */}
        <h2 className="text-sm uppercase tracking-widest opacity-50 mt-8">
          System
        </h2>

        {/* Security */}
        <GlassCard className="hover:scale-[1.01] transition-all">
          <div className="flex justify-between items-center">
            <div className="flex items-center gap-4">
              <div className="p-3 rounded-xl bg-green-500/10 text-green-500">
                <Shield size={20} />
              </div>
              <div>
                <h2 className="font-semibold">Security</h2>
                <p className="text-sm opacity-70">
                  AI model & evidence protection enabled
                </p>
              </div>
            </div>

            <span className="px-3 py-1 text-sm rounded-full bg-green-500/10 text-green-500 border border-green-500/20">
              Active
            </span>
          </div>
        </GlassCard>

        {/* Data */}
        <GlassCard className="hover:scale-[1.01] transition-all">
          <div className="flex justify-between items-center">
            <div className="flex items-center gap-4">
              <div className="p-3 rounded-xl bg-indigo-500/10 text-indigo-500">
                <Database size={20} />
              </div>
              <div>
                <h2 className="font-semibold">Verification History</h2>
                <p className="text-sm opacity-70">
                  Stored securely for audits & research
                </p>
              </div>
            </div>

            <span className="px-3 py-1 text-sm rounded-full bg-indigo-500/10 text-indigo-500 border border-indigo-500/20">
              Enabled
            </span>
          </div>
        </GlassCard>

      </div>
    </div>
  );
}

/* Toggle Switch Component */
function ToggleSwitch({ defaultChecked }) {
  return (
    <label className="relative inline-flex items-center cursor-pointer">
      <input type="checkbox" className="sr-only peer" defaultChecked={defaultChecked} />
      <div className="w-11 h-6 bg-gray-300 peer-checked:bg-purple-600 rounded-full transition"></div>
      <div className="absolute left-1 top-1 w-4 h-4 bg-white rounded-full transition peer-checked:translate-x-5"></div>
    </label>
  );
}