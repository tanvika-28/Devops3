"use client";
import React from "react";
import { 
  Zap, 
  Cpu, 
  Activity, 
  AlertTriangle, 
  Database, 
  Layers, 
  Clock, 
  RefreshCw, 
  HardDrive, 
  Flame, 
  HelpCircle,
} from "lucide-react";

export interface FailureModeItem {
  id: string;
  name: string;
  severity: "P1" | "P2" | "P3" | "P4";
  icon: any;
  episodeId: string;
  incidentId: string;
  predictedFailure: string;
  ttf: string;
  prob: number;
  metricName: string;
  metricValue: string;
  metricTrend: string;
  classifierConfidence: number;
  warnCount: number;
  criticalCount: number;
  rulesMatched: number;
  blastSize: number;
  dataStreamPct: number;
  runbooks: string[];
  reliabilityState: string;
  mtbf: string;
  mttr: string;
  weibull: string;
}

export const FAILURE_MODES: FailureModeItem[] = [
  {
    id: "memory_leak",
    name: "Memory Leak",
    severity: "P3",
    icon: Cpu,
    episodeId: "ep_00013_MEMORY_LEAK",
    incidentId: "INC-1862",
    predictedFailure: "OOMKilled",
    ttf: "10m 12s",
    prob: 93,
    metricName: "heap_mb",
    metricValue: "3,248 MB",
    metricTrend: "Rising +",
    classifierConfidence: 97,
    warnCount: 3,
    criticalCount: 1,
    rulesMatched: 3,
    blastSize: 1,
    dataStreamPct: 99,
    reliabilityState: "Degrading",
    mtbf: "96.5%",
    mttr: "2.4 h",
    weibull: "88.5%",
    runbooks: [
      "Restart Service",
      "Capture Heap Dump",
      "Review Recent Deploys",
      "Check for Retained Objects",
      "Increase JVM Heap",
      "Monitor GC Pauses"
    ]
  },
  {
    id: "cpu_saturation",
    name: "CPU Saturation",
    severity: "P2",
    icon: Zap,
    episodeId: "ep_00014_CPU_SATURATION",
    incidentId: "INC-1863",
    predictedFailure: "Thread Starvation",
    ttf: "4m 45s",
    prob: 96,
    metricName: "cpu_utilization",
    metricValue: "94.8 %",
    metricTrend: "Spiking ▲",
    classifierConfidence: 95,
    warnCount: 4,
    criticalCount: 2,
    rulesMatched: 4,
    blastSize: 3,
    dataStreamPct: 98,
    reliabilityState: "Critical",
    mtbf: "91.2%",
    mttr: "1.8 h",
    weibull: "84.0%",
    runbooks: [
      "Auto-Scale Pods",
      "Kill High-CPU Worker",
      "Throttle Batch Jobs",
      "Inspect Thread Dumps",
      "Profile Hot Methods",
      "Adjust CPU Limits"
    ]
  },
  {
    id: "latency_spike",
    name: "Latency Spike",
    severity: "P1",
    icon: Activity,
    episodeId: "ep_00015_LATENCY_SPIKE",
    incidentId: "INC-1864",
    predictedFailure: "SLA Breach & Timeout",
    ttf: "1m 20s",
    prob: 98,
    metricName: "p99_latency",
    metricValue: "1,840 ms",
    metricTrend: "Surging ▲",
    classifierConfidence: 99,
    warnCount: 5,
    criticalCount: 3,
    rulesMatched: 5,
    blastSize: 4,
    dataStreamPct: 99,
    reliabilityState: "Unstable",
    mtbf: "88.0%",
    mttr: "3.1 h",
    weibull: "92.1%",
    runbooks: [
      "Enable Circuit Breaker",
      "Flush Edge Cache",
      "Failover to Secondary",
      "Drain Slow Node",
      "Increase Request Timeout",
      "Notify On-Call SRE"
    ]
  },
  {
    id: "error_storm",
    name: "Error Storm",
    severity: "P1",
    icon: AlertTriangle,
    episodeId: "ep_00016_ERROR_STORM",
    incidentId: "INC-1865",
    predictedFailure: "Cascade API Failure",
    ttf: "0m 45s",
    prob: 99,
    metricName: "error_rate",
    metricValue: "18.4 %",
    metricTrend: "Spiking ▲",
    classifierConfidence: 99,
    warnCount: 6,
    criticalCount: 4,
    rulesMatched: 6,
    blastSize: 5,
    dataStreamPct: 97,
    reliabilityState: "Failing",
    mtbf: "82.4%",
    mttr: "4.2 h",
    weibull: "94.5%",
    runbooks: [
      "Rollback Last Release",
      "Enable Rate Limiting",
      "Toggle Maintenance Mode",
      "Check Upstream API",
      "Inspect Exception Logs",
      "Notify Incident Commander"
    ]
  },
  {
    id: "db_slowdown",
    name: "DB Slowdown",
    severity: "P2",
    icon: Database,
    episodeId: "ep_00017_DB_SLOWDOWN",
    incidentId: "INC-1866",
    predictedFailure: "Connection Pool Exhaustion",
    ttf: "6m 10s",
    prob: 91,
    metricName: "db_query_time_ms",
    metricValue: "850 ms",
    metricTrend: "Rising +",
    classifierConfidence: 92,
    warnCount: 3,
    criticalCount: 2,
    rulesMatched: 3,
    blastSize: 2,
    dataStreamPct: 100,
    reliabilityState: "Degrading",
    mtbf: "94.1%",
    mttr: "2.1 h",
    weibull: "87.0%",
    runbooks: [
      "Terminate Long Queries",
      "Scale Read Replicas",
      "Clear Query Cache",
      "Increase Pool Max",
      "Optimize Missing Index",
      "Check DB Lock Contention"
    ]
  },
  {
    id: "queue_backup",
    name: "Queue Backup",
    severity: "P3",
    icon: Layers,
    episodeId: "ep_00018_QUEUE_BACKUP",
    incidentId: "INC-1867",
    predictedFailure: "Buffer Overflow",
    ttf: "15m 30s",
    prob: 85,
    metricName: "queue_lag",
    metricValue: "14,250 msgs",
    metricTrend: "Rising +",
    classifierConfidence: 89,
    warnCount: 2,
    criticalCount: 1,
    rulesMatched: 2,
    blastSize: 1,
    dataStreamPct: 98,
    reliabilityState: "Stable",
    mtbf: "97.8%",
    mttr: "1.2 h",
    weibull: "80.4%",
    runbooks: [
      "Spin Up Worker Pods",
      "Pause Dead Letter Queue",
      "Increase Batch Size",
      "Purge Stale Messages",
      "Scale Consumer Threads",
      "Inspect Processing Bottleneck"
    ]
  },
  {
    id: "dependency_timeout",
    name: "Dependency Timeout",
    severity: "P2",
    icon: Clock,
    episodeId: "ep_00019_DEPENDENCY_TIMEOUT",
    incidentId: "INC-1868",
    predictedFailure: "Upstream Payment Failure",
    ttf: "3m 15s",
    prob: 94,
    metricName: "gateway_timeout_rate",
    metricValue: "12.5 %",
    metricTrend: "Rising +",
    classifierConfidence: 94,
    warnCount: 4,
    criticalCount: 2,
    rulesMatched: 4,
    blastSize: 3,
    dataStreamPct: 99,
    reliabilityState: "Degrading",
    mtbf: "90.5%",
    mttr: "2.6 h",
    weibull: "89.2%",
    runbooks: [
      "Reroute to Backup Provider",
      "Enable Degradation Mode",
      "Increase Read Timeout",
      "Retry Backoff Strategy",
      "Isolate Dependency Span",
      "Contact Vendor Support"
    ]
  },
  {
    id: "bad_deploy",
    name: "Bad Deploy",
    severity: "P1",
    icon: Flame,
    episodeId: "ep_00020_BAD_DEPLOY",
    incidentId: "INC-1869",
    predictedFailure: "NullPointer CrashLoop",
    ttf: "0m 30s",
    prob: 100,
    metricName: "crash_loop_backoff",
    metricValue: "4 Pods",
    metricTrend: "Critical !",
    classifierConfidence: 100,
    warnCount: 5,
    criticalCount: 4,
    rulesMatched: 6,
    blastSize: 6,
    dataStreamPct: 96,
    reliabilityState: "Critical",
    mtbf: "79.0%",
    mttr: "5.0 h",
    weibull: "96.0%",
    runbooks: [
      "Immediate Blue-Green Rollback",
      "Revert Git Tag",
      "Block Canary Traffic",
      "Export Crash Dump",
      "Lock Deployment Pipeline",
      "Page Dev Team Lead"
    ]
  },
  {
    id: "retry_storm",
    name: "Retry Storm",
    severity: "P3",
    icon: RefreshCw,
    episodeId: "ep_00021_RETRY_STORM",
    incidentId: "INC-1870",
    predictedFailure: "Self-Inflicted DDoS",
    ttf: "8m 00s",
    prob: 89,
    metricName: "retry_count_per_sec",
    metricValue: "4,800 req/s",
    metricTrend: "Rising +",
    classifierConfidence: 90,
    warnCount: 3,
    criticalCount: 1,
    rulesMatched: 3,
    blastSize: 2,
    dataStreamPct: 99,
    reliabilityState: "Degrading",
    mtbf: "93.4%",
    mttr: "1.9 h",
    weibull: "83.5%",
    runbooks: [
      "Inject Exponential Jitter",
      "Cap Max Retries to 2",
      "Enable Adaptive Throttling",
      "Apply Token Bucket Limiter",
      "Clear Client Queue",
      "Inspect SDK Configuration"
    ]
  },
  {
    id: "disk_io_saturation",
    name: "Disk IO Saturation",
    severity: "P2",
    icon: HardDrive,
    episodeId: "ep_00022_DISK_IO",
    incidentId: "INC-1871",
    predictedFailure: "IOPS Throttling & Hang",
    ttf: "12m 40s",
    prob: 92,
    metricName: "disk_iops_utilization",
    metricValue: "99.1 %",
    metricTrend: "Saturated !",
    classifierConfidence: 93,
    warnCount: 4,
    criticalCount: 2,
    rulesMatched: 4,
    blastSize: 2,
    dataStreamPct: 98,
    reliabilityState: "Warning",
    mtbf: "92.0%",
    mttr: "2.3 h",
    weibull: "86.1%",
    runbooks: [
      "Truncate Debug Logs",
      "Rotate Access Logs",
      "Expand EBS IOPS Volume",
      "Move Temp Storage to NVMe",
      "Disable Unbuffered Writes",
      "Run Disk Cleanup Script"
    ]
  },
  {
    id: "cascading_failure",
    name: "Cascading Failure",
    severity: "P1",
    icon: Flame,
    episodeId: "ep_00023_CASCADING_FAILURE",
    incidentId: "INC-1872",
    predictedFailure: "Total System Outage",
    ttf: "1m 05s",
    prob: 99,
    metricName: "unhealthy_services",
    metricValue: "7 Services",
    metricTrend: "Spreading ▲",
    classifierConfidence: 99,
    warnCount: 7,
    criticalCount: 5,
    rulesMatched: 7,
    blastSize: 7,
    dataStreamPct: 95,
    reliabilityState: "Failing",
    mtbf: "75.0%",
    mttr: "6.5 h",
    weibull: "98.0%",
    runbooks: [
      "Trigger Global Load Shedding",
      "Isolate Failure Domain",
      "Cut Off Non-Critical Services",
      "Fallback to Static CDN",
      "Activate Disaster Recovery",
      "Initiate Executive Bridge"
    ]
  },
  {
    id: "cache_stampede",
    name: "Cache Stampede",
    severity: "P2",
    icon: Database,
    episodeId: "ep_00025_CACHE_STAMPEDE",
    incidentId: "INC-1874",
    predictedFailure: "Cache Exhaustion",
    ttf: "5m 15s",
    prob: 92,
    metricName: "cache_miss_rate",
    metricValue: "87.3 %",
    metricTrend: "Spiking ▲",
    classifierConfidence: 94,
    warnCount: 4,
    criticalCount: 2,
    rulesMatched: 3,
    blastSize: 3,
    dataStreamPct: 98,
    reliabilityState: "Degrading",
    mtbf: "92.5%",
    mttr: "2.0 h",
    weibull: "85.0%",
    runbooks: [
      "Pre-warm Cache",
      "Enable Query Cache",
      "Scale Redis Replica",
      "Throttle Cache Misses",
      "Inspect Cache Keys",
      "Check Redis CPU"
    ]
  },
  {
    id: "unknown",
    name: "Unknown",
    severity: "P4",
    icon: HelpCircle,
    episodeId: "ep_00024_UNKNOWN",
    incidentId: "INC-1873",
    predictedFailure: "Unclassified Anomaly",
    ttf: "N/A",
    prob: 45,
    metricName: "novel_log_template_count",
    metricValue: "3 Patterns",
    metricTrend: "Monitoring ~",
    classifierConfidence: 55,
    warnCount: 1,
    criticalCount: 0,
    rulesMatched: 1,
    blastSize: 1,
    dataStreamPct: 100,
    reliabilityState: "Normal",
    mtbf: "99.2%",
    mttr: "0.5 h",
    weibull: "72.0%",
    runbooks: [
      "Trigger LLM Deep Diagnostic",
      "Collect Full Trace Capture",
      "Compare Baseline Metrics",
      "Flag for SRE Investigation",
      "Record Feature Vector",
      "Suppress Repeat Alert"
    ]
  }
];

interface SidebarProps {
  selectedModeId: string;
  onSelectMode: (modeId: string) => void;
}

export function Sidebar({ selectedModeId, onSelectMode }: SidebarProps) {
  const getSeverityBadge = (sev: "P1" | "P2" | "P3" | "P4") => {
    switch (sev) {
      case "P1":
        return "bg-rose-500/25 text-rose-300 border-rose-500/60 shadow-sm shadow-rose-500/20";
      case "P2":
        return "bg-amber-500/25 text-amber-300 border-amber-500/60 shadow-sm shadow-amber-500/20";
      case "P3":
        return "bg-yellow-500/25 text-yellow-300 border-yellow-500/60 shadow-sm shadow-yellow-500/20";
      case "P4":
        return "bg-emerald-500/25 text-emerald-300 border-emerald-500/60 shadow-sm shadow-emerald-500/20";
    }
  };

  return (
    <aside className="w-64 bg-[#0e101d] border-r border-[#232742] flex flex-col h-screen text-slate-300 select-none flex-shrink-0">
      {/* Brand Header */}
      <div className="p-5 border-b border-[#232742] flex items-center space-x-3 bg-[#0a0b14]">
        <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-cyan-500 via-indigo-600 to-purple-600 flex items-center justify-center font-black text-white shadow-lg shadow-indigo-500/30 ring-1 ring-white/20">
          S
        </div>
        <div>
          <h1 className="font-black text-white text-lg tracking-wider font-mono flex items-center space-x-1">
            <span>SENTINEL</span>
          </h1>
          <p className="text-[11px] text-cyan-400 font-bold tracking-widest uppercase">Action Engine</p>
        </div>
      </div>

      {/* Section Header */}
      <div className="px-5 pt-4 pb-2 flex justify-between items-center">
        <p className="text-[11px] font-black text-indigo-400 uppercase tracking-widest font-mono">
          FAILURE MODES
        </p>
        <span className="text-[10px] font-mono text-slate-400 bg-[#16182c] px-2 py-0.5 rounded border border-[#232742]">
          {FAILURE_MODES.length} Modes
        </span>
      </div>

      {/* Failure Modes List */}
      <nav className="flex-1 px-3 py-1 space-y-1 overflow-y-auto">
        {FAILURE_MODES.map((mode) => {
          const isSelected = selectedModeId === mode.id;
          const Icon = mode.icon;
          return (
            <button
              key={mode.id}
              onClick={() => onSelectMode(mode.id)}
              className={`w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-semibold text-xs transition-all duration-200 ${
                isSelected
                  ? "bg-gradient-to-r from-indigo-600/30 to-purple-600/30 text-white shadow-lg shadow-indigo-500/15 border border-indigo-500/50 ring-1 ring-indigo-500/30"
                  : "text-slate-400 hover:bg-[#16192e] hover:text-slate-200"
              }`}
            >
              <div className="flex items-center space-x-2.5 truncate pr-2">
                <Icon className={`w-4 h-4 flex-shrink-0 transition-colors ${isSelected ? "text-cyan-400" : "text-slate-400"}`} />
                <span className="truncate">{mode.name}</span>
              </div>
              <span
                className={`px-2 py-0.5 rounded text-[10px] font-extrabold border font-mono ${getSeverityBadge(
                  mode.severity
                )}`}
              >
                {mode.severity}
              </span>
            </button>
          );
        })}
      </nav>

      {/* Footer Status */}
      <div className="p-4 border-t border-[#232742] text-[11px] text-slate-400 flex justify-between items-center bg-[#090a12]">
        <div className="flex items-center space-x-2">
          <span className="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse shadow-sm shadow-emerald-400/50"></span>
          <span className="font-mono text-slate-300">Version v1.4.2</span>
        </div>
        <span className="text-emerald-400 font-bold tracking-wide uppercase text-[10px] bg-emerald-500/10 px-2 py-0.5 rounded border border-emerald-500/30">
          Online
        </span>
      </div>
    </aside>
  );
}
