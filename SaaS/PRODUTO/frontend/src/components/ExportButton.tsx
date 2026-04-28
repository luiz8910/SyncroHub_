"use client";

import { exportCsvUrl } from "@/lib/api/produto";

interface Props {
  runId?: string;
  disabled?: boolean;
}

export function ExportButton({ runId, disabled }: Props) {
  function handleExport() {
    const url = exportCsvUrl(runId);
    const a = document.createElement("a");
    a.href = url;
    a.download = "validacao_produto.csv";
    a.click();
  }

  return (
    <button
      onClick={handleExport}
      disabled={disabled}
      className="flex items-center gap-2 px-4 py-2 rounded-lg border border-gray-300 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50 disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
    >
      <span>↓</span>
      Exportar CSV
    </button>
  );
}
