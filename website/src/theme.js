import { useSyncExternalStore } from 'react';

const STORAGE_KEY = 'theme';

// 'system' follows the OS setting, 'light' and 'dark' override it
function readSavedTheme() {
  try {
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved === 'light' || saved === 'dark') return saved;
  } catch (e) {
    // Storage unavailable, fall back to the system theme
  }
  return 'system';
}

// One shared value, so the Navbar toggle and the Settings select stay in sync
let currentTheme = readSavedTheme();
const listeners = new Set();

function subscribe(listener) {
  listeners.add(listener);
  return () => {
    listeners.delete(listener);
  };
}

export function setTheme(theme) {
  currentTheme = theme;
  const root = document.documentElement;
  if (theme === 'system') delete root.dataset.theme;
  else root.dataset.theme = theme;
  try {
    if (theme === 'system') localStorage.removeItem(STORAGE_KEY);
    else localStorage.setItem(STORAGE_KEY, theme);
  } catch (e) {
    // Storage can be unavailable (private mode, blocked site data), the theme still applies for this visit
  }
  listeners.forEach((listener) => listener());
}

/** Returns [theme, setTheme]; theme is 'system' | 'light' | 'dark'. */
export function useTheme() {
  const theme = useSyncExternalStore(subscribe, () => currentTheme);
  return [theme, setTheme];
}
