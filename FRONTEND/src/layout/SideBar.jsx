import { NavLink } from "react-router-dom";
import { LayoutDashboard, Search, History, Settings, ChevronLeft } from "lucide-react";
import { useState } from "react";

export default function Sidebar() {
  const [collapsed, setCollapsed] = useState(false);

  const menu = [
    { name: "Dashboard", icon: LayoutDashboard, path: "/dashboard" },
    { name: "Verify Claim", icon: Search, path: "/verify" },
    { name: "History", icon: History, path: "/history" },
    { name: "Settings", icon: Settings, path: "/settings" },
  ];

  return (
    <div className={`h-screen bg-white/5 backdrop-blur-xl border-r border-white/10 transition-all duration-300 ${collapsed ? "w-20" : "w-64"} flex flex-col`}>

      {/* Brand */}
      <div className="flex items-center justify-between p-4 border-b border-white/10">
        {!collapsed && (
          <span className="text-xl font-bold text-purple-400">
            TruthLens
          </span>
        )}
        <button
          onClick={() => setCollapsed(!collapsed)}
          className="p-2 rounded-lg hover:bg-white/10"
        >
          <ChevronLeft className={`transition ${collapsed && "rotate-180"}`} />
        </button>
      </div>

      {/* Menu */}
      <div className="flex-1 mt-6 space-y-2 px-3">
        {menu.map((item, i) => {
          const Icon = item.icon;
          return (
            <NavLink
              key={i}
              to={item.path}
              className={({ isActive }) =>
                `flex items-center gap-4 p-3 rounded-xl transition 
                ${isActive ? "bg-purple-600/30 text-purple-300" : "hover:bg-white/10"}`
              }
            >
              <Icon className="w-5 h-5" />
              {!collapsed && <span>{item.name}</span>}
            </NavLink>
          );
        })}
      </div>

    </div>
  );
}
