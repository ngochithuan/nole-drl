import { useState } from 'react';

/** useState that is saved to localStorage; only values in `allowed` are restored. */
export function useStoredState(key, defaultValue, allowed) {
  const [value, setValue] = useState(() => {
    try {
      const saved = localStorage.getItem(key);
      if (allowed.includes(saved)) return saved;
    } catch (e) {
      // Storage unavailable, use the default
    }
    return defaultValue;
  });

  const update = (next) => {
    setValue(next);
    try {
      localStorage.setItem(key, next);
    } catch (e) {
      // Still works for this visit
    }
  };

  return [value, update];
}
