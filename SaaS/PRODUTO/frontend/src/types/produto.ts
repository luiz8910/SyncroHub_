export type Severity = "critical" | "warning" | "info";
export type RunStatus = "running" | "completed" | "failed";
export type TriggeredBy = "manual" | "scheduled";

export interface ValidationItem {
  reference_code: string;
  reference_id: number;
  reference_name: string;
  color_name: string | null;
  product_code: number | null;
  product_sku: string | null;
  field: string;
  rule: string;
  severity: Severity;
  message: string;
  value: string | null;
}

export interface ValidationRunSummary {
  id: string;
  started_at: string;
  finished_at: string | null;
  status: RunStatus;
  total_references: number;
  total_items: number;
  critical_count: number;
  warning_count: number;
  info_count: number;
  triggered_by: TriggeredBy;
}

export interface ValidationRunDetail extends ValidationRunSummary {
  error_message: string | null;
  items: ValidationItem[];
}
