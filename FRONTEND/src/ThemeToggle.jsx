import { useTheme } from "../context/ThemeContext";

export default function ThemeToggle() {
  const { dark, setDark } = useTheme();

  return (
    <button
      onClick={() => setDark(!dark)}
      className="px-4 py-2 rounded-xl bg-white/10 hover:bg-white/20 transition text-sm"
    >
      {dark ? "🌞 Light" : "🌙 Dark"}
    </button>
  );
}
