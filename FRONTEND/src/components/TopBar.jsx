import { useLocation, useNavigate } from "react-router-dom";
import { useState, useRef, useEffect } from "react";
import { User, LogOut, Settings } from "lucide-react";
import Portal from "./Portal";

export default function TopBar() {
  const location = useLocation();
  const navigate = useNavigate();

  const [open, setOpen] = useState(false);
  const buttonRef = useRef(null);

  const user =
    JSON.parse(localStorage.getItem("user")) || {
      username: "GIRIDHARAN",
    };

  const titles = {
    "/dashboard": "DASHBOARD",
    "/verify": "VERIFY CLAIM",
    "/history": "HISTORY",
    "/settings": "SETTINGS",
    "/profile": "PROFILE",
  };

  // Close dropdown when clicking outside
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (!buttonRef.current) return;

      if (!buttonRef.current.contains(event.target)) {
        setOpen(false);
      }
    };

    document.addEventListener("click", handleClickOutside);

    return () => {
      document.removeEventListener("click", handleClickOutside);
    };
  }, []);

  // Safe navigation handler
  const handleNavigate = (path) => {
    setOpen(false);
    navigate(path);
  };

  // Get button position ONLY when open
  const rect =
    open && buttonRef.current
      ? buttonRef.current.getBoundingClientRect()
      : null;

   
  return (
    <header className="flex justify-between items-center px-6 py-4 bg-white/5 backdrop-blur-xl border-b border-white/10">
      <h1 className="text-xl md:text-4xl font-bold text-purple-400">
        {titles[location.pathname] || "TruthLens"}
      </h1>

      {/* Profile Button */}
      <div ref={buttonRef} className="relative">
        <button
          onClick={() => setOpen((prev) => !prev)}
          className="flex items-center gap-3 px-4 py-2 rounded-xl hover:bg-white/10 transition"
        >
          <div className="w-10 h-10 bg-gradient-to-r from-purple-500 to-pink-500 rounded-full flex items-center justify-center text-white">
            <User />
          </div>
          <span className="hidden md:block text-white">
            {user.username}
          </span>
        </button>
      </div>

      {/* Dropdown */}
      {open && rect && (
        <Portal>
          <div
            className="fixed w-52 bg-slate-900 border border-white/10 rounded-xl shadow-2xl z-[9999]"
            style={{
              top: rect.bottom + 12,
              left: rect.right - 208,
            }}
          >
            <button
              onClick={() => handleNavigate("/profile")}
              className="flex w-full items-center gap-3 px-4 py-3 hover:bg-white/10 text-white transition"
            >
              <User size={16} /> PROFILE
            </button>

            <button
              onClick={() => handleNavigate("/settings")}
              className="flex w-full items-center gap-3 px-4 py-3 hover:bg-white/10 text-white transition"
            >
              <Settings size={16} /> SETTINGS
            </button>

            <button
              onClick={() => {
                localStorage.clear();
                handleNavigate("/");
              }}
              className="flex w-full items-center gap-3 px-4 py-3 text-red-500 hover:bg-red-500/20 transition"
            >
              <LogOut size={16} /> LOGOUT
            </button>
          </div>
        </Portal>
      )}
    </header>
  );
}