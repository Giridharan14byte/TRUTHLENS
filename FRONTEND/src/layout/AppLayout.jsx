import { Outlet } from "react-router-dom";
import Sidebar from "../components/Sidebar";
import TopBar from "../components/TopBar";

export default function AppLayout() {
  return (
    <div className="flex min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-black text-white">
      <Sidebar />

      <div className="flex-1 flex flex-col">
        <TopBar />

        <main className="flex-1 p-6 overflow-y-auto">
          <Outlet />
        </main>

        <footer className="text-center text-xs text-slate-500 py-4 border-t border-white/10">
          TruthLens © 2026 • An Explainable AI for Online Content Credibility Analysis
        </footer>
      </div>
    </div>
  );
}
