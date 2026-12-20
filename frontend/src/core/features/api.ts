import { fetch } from "@/core/api/fetcher";
import { getBackendBaseURL } from "@/core/config";

export interface FeaturesResponse {
  voice_input?: {
    enabled: boolean;
    max_audio_bytes: number;
    max_duration_seconds: number;
  };
  run_inputs?: boolean;
  sidebar_run_status?: boolean;
  tool_approval?: {
    enabled: boolean;
    default_mode: "ask" | "auto" | "full";
    allowed_modes: ("ask" | "auto" | "full")[];
  };
  agents_api: { enabled: boolean };
  browser_control?: { enabled: boolean };
  mcp_tasks?: { enabled: boolean };
  subagent_batches?: {
    enabled?: boolean;
    repository_available?: boolean;
    worker_running?: boolean;
    max_running?: number;
  };
  conversation_references?: {
    enabled?: boolean;
    max_references?: number;
  };
  knowledge_base?: {
    scope_selection_enabled?: boolean;
  };
  // [argus patch #95] Absent on gateways that predate the flag: shown.
  capability_center?: { enabled: boolean };
  scheduled_tasks?: {
    available?: boolean;
    running?: boolean;
    tool_enabled?: boolean;
    group_notifications?: boolean;
    min_interval_seconds?: number;
    supports?: Record<string, boolean>;
    external?: boolean;
    channels?: string[];
  };
  thread_activity?: {
    available?: boolean;
  };
}

export interface ScheduledTasksFeature {
  /** The scheduled-task APIs exist on this server. */
  available: boolean;
  /** This Gateway's scheduler is running: tasks run on schedule and new tasks can be created. */
  running: boolean;
  /** Chats can create and manage tasks, and runs can pause their own schedule. */
  toolEnabled: boolean;
  /** Explicit support is required before submitting an additional Feishu group. */
  groupNotifications: boolean;
  /** Shortest interval and earliest one-time delay, in seconds. */
  minIntervalSeconds: number;
  /**
   * [argus patch #116] Which task features the backend offers. All of them
   * for DeerFlow's own scheduler; an external one (`scheduler.backend_class`,
   * patch #115) may offer fewer, and the page hides the rest.
   */
  supports?: ScheduledTaskSupports;
  /** An external scheduler runs the tasks (patch #115). */
  external?: boolean;
  /** [argus patch #120] IM channels it can deliver runs to (`channel:<name>`). */
  channels?: string[];
}

export type ScheduledTaskSupports = Record<
  | "goals"
  | "stop_condition"
  | "limits"
  | "interval"
  | "notes"
  | "create"
  | "edit"
  | "delete"
  | "once"
  | "context",
  boolean
>;

export const ALL_SCHEDULED_TASK_FEATURES: ScheduledTaskSupports = {
  goals: true,
  stop_condition: true,
  limits: true,
  interval: true,
  notes: true,
  create: true,
  edit: true,
  delete: true,
  once: true,
  context: true,
};

/**
 * Assumed when the backend sends no `scheduled_tasks` block (an older backend
 * or a test mock): the page keeps working as before, and chat-only copy (stop
 * conditions, "ask in any chat") stays hidden.
 */
export const DEFAULT_SCHEDULED_TASKS_FEATURE: ScheduledTasksFeature = {
  available: true,
  running: true,
  toolEnabled: false,
  groupNotifications: false,
  minIntervalSeconds: 60,
};

export interface ThreadActivityFeature {
  /**
   * The activity feed, read markers and unread state exist (SQL persistence).
   * When false the sidebar does not poll and chats are never marked read.
   */
  available: boolean;
  /** Optional sidebar run markers, independent of the activity feed. */
  sidebarRunStatus: boolean;
}

/** Assumed while loading, on error, and when an older backend sends no block. */
export const DEFAULT_THREAD_ACTIVITY_FEATURE: ThreadActivityFeature = {
  available: false,
  sidebarRunStatus: false,
};

export interface ConversationReferencesCapability {
  enabled: boolean;
  maxReferences: number;
}

export interface SubagentBatchesCapability {
  repositoryAvailable: boolean;
  workerRunning: boolean;
  maxRunning: number;
}

export async function fetchFeatures(
  signal?: AbortSignal,
): Promise<FeaturesResponse> {
  const res = await fetch(`${getBackendBaseURL()}/api/features`, { signal });
  if (!res.ok) {
    throw new Error(`Failed to load features: ${res.statusText}`);
  }
  return (await res.json()) as FeaturesResponse;
}

export async function fetchAgentsApiEnabled(): Promise<boolean> {
  return (await fetchFeatures()).agents_api.enabled;
}

export async function fetchBrowserControlEnabled(): Promise<boolean> {
  return (await fetchFeatures()).browser_control?.enabled ?? false;
}

export async function fetchMcpTasksEnabled(): Promise<boolean> {
  return (await fetchFeatures()).mcp_tasks?.enabled ?? false;
}

export async function fetchSubagentBatchesCapability(): Promise<SubagentBatchesCapability> {
  const feature = (await fetchFeatures()).subagent_batches;
  const legacyEnabled = feature?.enabled ?? false;
  return {
    repositoryAvailable: feature?.repository_available ?? legacyEnabled,
    workerRunning: feature?.worker_running ?? legacyEnabled,
    maxRunning: feature?.max_running ?? 0,
  };
}

export async function fetchConversationReferencesCapability(): Promise<ConversationReferencesCapability> {
  const features = await fetchFeatures();
  const capability = features.conversation_references;
  const maxReferences = capability?.max_references;
  return {
    enabled: capability?.enabled === true,
    maxReferences:
      typeof maxReferences === "number" &&
      Number.isInteger(maxReferences) &&
      maxReferences > 0
        ? maxReferences
        : 0,
  };
}

export async function fetchKnowledgeBaseFeature(): Promise<{
  scopeSelectionEnabled: boolean;
}> {
  const feature = (await fetchFeatures()).knowledge_base;
  return {
    scopeSelectionEnabled: feature?.scope_selection_enabled ?? false,
  };
}

export async function fetchCapabilityCenterEnabled(): Promise<boolean> {
  return (await fetchFeatures()).capability_center?.enabled ?? true;
}

export async function fetchScheduledTasksFeature(): Promise<ScheduledTasksFeature> {
  const feature = (await fetchFeatures()).scheduled_tasks;
  const defaults = DEFAULT_SCHEDULED_TASKS_FEATURE;
  const minInterval = feature?.min_interval_seconds;
  return {
    available:
      typeof feature?.available === "boolean"
        ? feature.available
        : defaults.available,
    running:
      typeof feature?.running === "boolean"
        ? feature.running
        : defaults.running,
    toolEnabled:
      typeof feature?.tool_enabled === "boolean"
        ? feature.tool_enabled
        : defaults.toolEnabled,
    groupNotifications: feature?.group_notifications === true,
    minIntervalSeconds:
      typeof minInterval === "number" &&
      Number.isInteger(minInterval) &&
      minInterval > 0
        ? minInterval
        : defaults.minIntervalSeconds,
    // Only when the backend reports them (patch #115): absent = DeerFlow's
    // own scheduler with every feature.
    ...(feature?.supports !== undefined
      ? { supports: supportsOf(feature.supports) }
      : {}),
    ...(feature?.external === true ? { external: true } : {}),
    ...(Array.isArray(feature?.channels)
      ? {
          channels: feature.channels.filter(
            (name): name is string => typeof name === "string" && name !== "",
          ),
        }
      : {}),
  };
}

/** A missing or partial `supports` block means "everything" for the missing keys. */
function supportsOf(value: unknown): ScheduledTaskSupports {
  const out = { ...ALL_SCHEDULED_TASK_FEATURES };
  if (!value || typeof value !== "object" || Array.isArray(value)) {
    return out;
  }
  for (const key of Object.keys(out) as (keyof ScheduledTaskSupports)[]) {
    const offered: unknown = Reflect.get(value, key);
    if (typeof offered === "boolean") {
      out[key] = offered;
    }
  }
  return out;
}

export async function fetchThreadActivityFeature(): Promise<ThreadActivityFeature> {
  const features = await fetchFeatures();
  return {
    available: features.thread_activity?.available === true,
    sidebarRunStatus: features.sidebar_run_status === true,
  };
}
