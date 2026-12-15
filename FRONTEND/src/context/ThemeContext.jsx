import { createContext, useContext, useEffect, useState } from "react";

const ThemeContext = createContext();

export const ThemeProvider = ({ children }) => {
  const [theme, setTheme] = useState("dark"); // Default = dark

  useEffect(() => {
    const saved = localStorage.getItem("truthlens-theme");
    if (saved) setTheme(saved);
    else setTheme("dark");
  }, []);

  useEffect(() => {
  document.documentElement.setAttribute("data-theme", theme);

  // 🔥 This is what Tailwind & CSS need
  document.documentElement.classList.remove("dark", "light");
  document.documentElement.classList.add(theme);

  localStorage.setItem("truthlens-theme", theme);
}, [theme]);


  const toggleTheme = () => {
    setTheme((prev) => (prev === "dark" ? "light" : "dark"));
  };

  return (
    <ThemeContext.Provider value={{ theme, setTheme, toggleTheme }}>
      {children}
    </ThemeContext.Provider>
  );
};

export const useTheme = () => useContext(ThemeContext);
