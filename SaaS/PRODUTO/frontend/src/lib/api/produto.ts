import type { ValidationRunDetail, ValidationRunSummary } from "@/types/produto";

const BASE = "/api/produto";

async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const res = await fetch(url, { ...options, cache: "no-store" });
  if (!res.ok) {
    const body = await res.text();
    throw new Error(`${res.status}: ${body}`);
  }
  return res.json() as Promise<T>;
}

export async function triggerValidation(): Promise<ValidationRunDetail> {
  return request<ValidationRunDetail>(`${BASE}/validar`, { method: "POST" });
}

export async function listRuns(limit = 20, offset = 0): Promise<ValidationRunSummary[]> {
  return request<ValidationRunSummary[]>(`${BASE}/resultados?limit=${limit}&offset=${offset}`);
}

export async function getRunDetail(runId: string): Promise<ValidationRunDetail> {
  return request<ValidationRunDetail>(`${BASE}/resultados/${runId}`);
}

export function exportCsvUrl(runId?: string): string {
  return runId ? `${BASE}/exportar.csv?run_id=${runId}` : `${BASE}/exportar.csv`;
}
