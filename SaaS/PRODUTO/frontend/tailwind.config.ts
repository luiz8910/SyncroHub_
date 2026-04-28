import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        critical: { bg: "#FEE2E2", text: "#991B1B", border: "#FCA5A5" },
        warning: { bg: "#FEF9C3", text: "#854D0E", border: "#FDE047" },
        info: { bg: "#DBEAFE", text: "#1E40AF", border: "#93C5FD" },
      },
    },
  },
  plugins: [],
};

export default config;
