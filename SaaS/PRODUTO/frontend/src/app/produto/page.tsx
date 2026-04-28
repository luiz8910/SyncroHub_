"use client";

import { useState, useEffect } from "react";
import { SummaryCards } from "@/components/SummaryCards";
import { ValidationTable } from "@/components/ValidationTable";
import { ExportButton } from "@/components/ExportButton";
import { triggerValidation, listRuns, getRunDetail } from "@/lib/api/produto";
import type { ValidationRunDetail, ValidationRunSummary } from "@/types/produto";

export default function ProdutoPage() {
  const [runs, setRuns] = useState<ValidationRunSummary[]>([]);
  const [activeRun, setActiveRun] = useState<ValidationRunDetail | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadRuns();
  }, []);

  async function loadRuns() {
    try {
      const data = await listRuns();
      setRuns(data);
      if (data.length > 0 && !activeRun) {
        const detail = await getRunDetail(data[0].id);
        setActiveRun(detail);
      }
    } catch {
      // no runs yet
    }
  }

  async function handleValidar() {
    setLoading(true);
    setError(null);
    try {
      const run = await triggerValidation();
      setActiveRun(run);
      await loadRuns();
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : "Erro ao validar");
    } finally {
      setLoading(false);
    }
  }

  async function handleSelectRun(runId: string) {
    try {
      const detail = await getRunDetail(runId);
      setActiveRun(detail);
    } catch {
      setError("Erro ao carregar run");
    }
  }

  const lastRunAt = activeRun?.started_at
    ? new Date(activeRun.started_at).toLocaleString("pt-BR")
    : null;

  return (
    <div className="space-y-6">
      {/* Header row */}
      <div className="flex flex-wrap gap-3 items-center justify-between">
        <div>
          <h1 className="text-xl font-bold text-gray-900">Validação de Cadastro de Produtos</h1>
          {lastRunAt && (
            <p className="text-xs text-gray-400 mt-0.5">
              Último run: {lastRunAt}{" "}
              <span className="ml-1">
                ({activeRun?.triggered_by === "scheduled" ? "agendado" : "manual"})
              </span>
            </p>
          )}
        </div>
        <div className="flex gap-3">
          <ExportButton runId={activeRun?.id} disabled={!activeRun} />
          <button
            onClick={handleValidar}
            disabled={loading}
            className="flex items-center gap-2 px-4 py-2 rounded-lg bg-blue-600 text-white text-sm font-medium hover:bg-blue-700 disabled:opacity-60 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? (
              <>
                <span className="inline-block w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                Validando...
              </>
            ) : (
              "Validar Agora"
            )}
          </button>
        </div>
      </div>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 rounded-lg px-4 py-3 text-sm">
          {error}
        </div>
      )}

      <SummaryCards run={activeRun} />

      {/* Run history selector */}
      {runs.length > 1 && (
        <div className="flex gap-2 items-center text-sm">
          <span className="text-gray-500">Histórico:</span>
          <div className="flex gap-1 flex-wrap">
            {runs.slice(0, 10).map((r) => (
              <button
                key={r.id}
                onClick={() => handleSelectRun(r.id)}
                className={`px-2 py-0.5 rounded border text-xs transition-colors ${
                  r.id === activeRun?.id
                    ? "bg-blue-600 text-white border-blue-600"
                    : "bg-white text-gray-600 border-gray-300 hover:bg-gray-50"
                }`}
              >
                {new Date(r.started_at).toLocaleDateString("pt-BR")}
                {r.critical_count > 0 && (
                  <span className="ml-1 text-red-400 font-bold">{r.critical_count}C</span>
                )}
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Table */}
      {activeRun?.items && activeRun.items.length > 0 ? (
        <ValidationTable items={activeRun.items} />
      ) : activeRun?.status === "completed" ? (
        <div className="text-center py-16 text-green-600 font-medium">
          Nenhuma ocorrência encontrada. Cadastros OK!
        </div>
      ) : !activeRun && !loading ? (
        <div className="text-center py-16 text-gray-400">
          Clique em <strong>Validar Agora</strong> para iniciar a primeira validação.
        </div>
      ) : null}
    </div>
  );
}
