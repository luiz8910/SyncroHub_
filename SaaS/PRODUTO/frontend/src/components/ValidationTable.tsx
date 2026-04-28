"use client";

import { useState, useMemo } from "react";
import type { Severity, ValidationItem } from "@/types/produto";
import { SeverityBadge } from "./SeverityBadge";

const PAGE_SIZE = 50;

interface Props {
  items: ValidationItem[];
}

const SEVERITY_ORDER: Record<Severity, number> = { critical: 0, warning: 1, info: 2 };

export function ValidationTable({ items }: Props) {
  const [severityFilter, setSeverityFilter] = useState<Severity | "all">("all");
  const [search, setSearch] = useState("");
  const [page, setPage] = useState(1);

  const filtered = useMemo(() => {
    return items
      .filter((i) => severityFilter === "all" || i.severity === severityFilter)
      .filter(
        (i) =>
          !search ||
          i.reference_code.toLowerCase().includes(search.toLowerCase()) ||
          i.reference_name.toLowerCase().includes(search.toLowerCase()) ||
          i.rule.toLowerCase().includes(search.toLowerCase())
      )
      .sort((a, b) => SEVERITY_ORDER[a.severity] - SEVERITY_ORDER[b.severity]);
  }, [items, severityFilter, search]);

  const totalPages = Math.ceil(filtered.length / PAGE_SIZE);
  const paginated = filtered.slice((page - 1) * PAGE_SIZE, page * PAGE_SIZE);

  function handleFilter(val: Severity | "all") {
    setSeverityFilter(val);
    setPage(1);
  }

  function handleSearch(val: string) {
    setSearch(val);
    setPage(1);
  }

  return (
    <div className="space-y-3">
      {/* Filters */}
      <div className="flex flex-wrap gap-3 items-center">
        <input
          type="text"
          placeholder="Buscar referência, nome ou regra..."
          value={search}
          onChange={(e) => handleSearch(e.target.value)}
          className="border border-gray-300 rounded px-3 py-1.5 text-sm w-72 focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
        <div className="flex gap-2">
          {(["all", "critical", "warning", "info"] as const).map((s) => (
            <button
              key={s}
              onClick={() => handleFilter(s)}
              className={`px-3 py-1 rounded text-xs font-medium border transition-colors ${
                severityFilter === s
                  ? "bg-gray-800 text-white border-gray-800"
                  : "bg-white text-gray-600 border-gray-300 hover:bg-gray-50"
              }`}
            >
              {s === "all" ? "Todos" : s === "critical" ? "Críticos" : s === "warning" ? "Alertas" : "Info"}
            </button>
          ))}
        </div>
        <span className="text-xs text-gray-400 ml-auto">{filtered.length} ocorrências</span>
      </div>

      {/* Table */}
      <div className="overflow-x-auto rounded-lg border border-gray-200">
        <table className="w-full text-sm">
          <thead className="bg-gray-50 text-xs text-gray-500 uppercase">
            <tr>
              <th className="px-4 py-3 text-left">Severidade</th>
              <th className="px-4 py-3 text-left">Referência</th>
              <th className="px-4 py-3 text-left">Cor / SKU</th>
              <th className="px-4 py-3 text-left">Campo</th>
              <th className="px-4 py-3 text-left">Regra</th>
              <th className="px-4 py-3 text-left">Mensagem</th>
              <th className="px-4 py-3 text-left">Valor</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-100 bg-white">
            {paginated.length === 0 ? (
              <tr>
                <td colSpan={7} className="text-center py-8 text-gray-400">
                  Nenhuma ocorrência encontrada.
                </td>
              </tr>
            ) : (
              paginated.map((item, idx) => (
                <tr key={idx} className="hover:bg-gray-50 transition-colors">
                  <td className="px-4 py-2.5">
                    <SeverityBadge severity={item.severity} />
                  </td>
                  <td className="px-4 py-2.5">
                    <p className="font-mono text-xs text-gray-500">{item.reference_code}</p>
                    <p className="text-gray-800 truncate max-w-[160px]" title={item.reference_name}>
                      {item.reference_name}
                    </p>
                  </td>
                  <td className="px-4 py-2.5 text-gray-600 text-xs">
                    {item.color_name && <p>{item.color_name}</p>}
                    {item.product_sku && <p className="font-mono">{item.product_sku}</p>}
                  </td>
                  <td className="px-4 py-2.5 font-mono text-xs text-gray-600">{item.field}</td>
                  <td className="px-4 py-2.5 font-mono text-xs text-gray-500">{item.rule}</td>
                  <td className="px-4 py-2.5 text-gray-700">{item.message}</td>
                  <td className="px-4 py-2.5 font-mono text-xs text-gray-500 max-w-[120px] truncate" title={item.value ?? ""}>
                    {item.value ?? "—"}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="flex justify-end gap-2 items-center text-sm">
          <button
            disabled={page === 1}
            onClick={() => setPage((p) => p - 1)}
            className="px-3 py-1 rounded border border-gray-300 disabled:opacity-40 hover:bg-gray-50"
          >
            ← Anterior
          </button>
          <span className="text-gray-500">
            {page} / {totalPages}
          </span>
          <button
            disabled={page === totalPages}
            onClick={() => setPage((p) => p + 1)}
            className="px-3 py-1 rounded border border-gray-300 disabled:opacity-40 hover:bg-gray-50"
          >
            Próxima →
          </button>
        </div>
      )}
    </div>
  );
}
