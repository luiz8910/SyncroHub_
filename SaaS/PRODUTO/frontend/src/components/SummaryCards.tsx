import type { ValidationRunSummary } from "@/types/produto";

interface Props {
  run: ValidationRunSummary | null;
}

export function SummaryCards({ run }: Props) {
  const cards = [
    {
      label: "Referências",
      value: run?.total_references ?? "—",
      style: "bg-white border border-gray-200",
      valueStyle: "text-gray-800",
    },
    {
      label: "Críticos",
      value: run?.critical_count ?? "—",
      style: "bg-red-50 border border-red-200",
      valueStyle: "text-red-700",
    },
    {
      label: "Alertas",
      value: run?.warning_count ?? "—",
      style: "bg-yellow-50 border border-yellow-200",
      valueStyle: "text-yellow-700",
    },
    {
      label: "Informativos",
      value: run?.info_count ?? "—",
      style: "bg-blue-50 border border-blue-200",
      valueStyle: "text-blue-700",
    },
  ];

  return (
    <div className="grid grid-cols-2 gap-4 sm:grid-cols-4">
      {cards.map((c) => (
        <div key={c.label} className={`rounded-lg p-4 ${c.style}`}>
          <p className="text-xs text-gray-500 uppercase tracking-wide">{c.label}</p>
          <p className={`mt-1 text-3xl font-bold ${c.valueStyle}`}>{c.value}</p>
        </div>
      ))}
    </div>
  );
}
