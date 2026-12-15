import { motion } from "framer-motion";
import { useTheme } from "../context/ThemeContext";

export default function GlassCard({ children }) {
  const { theme } = useTheme();

  return (
    <motion.div
      whileHover={{ scale: 1.02 }}
      className={`
        rounded-xl p-6 shadow-xl transition-all backdrop-blur-xl border
        ${
          theme === "dark"
            ? "bg-white/5 border-white/10"
            : "bg-white/70 border-pink-300/40 shadow-pink-300/30"
        }
      `}
    >
      {children}
    </motion.div>
  );
}
