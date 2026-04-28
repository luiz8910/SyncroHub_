import clsx from "clsx";
import type { Severity } from "@/types/produto";

const LABELS: Record<Severity, string> = {
  critical: "Crítico",
  warning: "Alerta",
  info: "Info",
};

const STYLES: Record<Severity, string> = {
  critical: "bg-red-100 text-red-800 border border-red-300",
  warning: "bg-yellow-100 text-yellow-800 border border-yellow-300",
  info: "bg-blue-100 text-blue-800 border border-blue-300",
};

export function SeverityBadge({ severity }: { severity: Severity }) {
  return (
    <span className={clsx("inline-block px-2 py-0.5 rounded text-xs font-semibold", STYLES[severity])}>
      {LABELS[severity]}
    </span>
  );
}
