"use client";

import React, { useState, useEffect } from "react";
import { Sidebar, FAILURE_MODES, FailureModeItem } from "@/components/layout/Sidebar";
import { Navbar } from "@/components/layout/Navbar";
import { 
  AlertTriangle, 
  CheckCircle2, 
  TrendingUp, 
  Zap, 
  ShieldCheck, 
} from "lucide-react";
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";

export default function AIOpsDashboard() {
  const [selectedModeId, setSelectedModeId] = useState<string>("memory_leak");
  const [activeMode, setActiveMode] = useState<FailureModeItem>(FAILURE_MODES[0]);
  const [executedAction, setExecutedAction] = useState<string | null>(null);
  const [chartData, setChartData] = useState<any[]>([]);
  const [reliabilityData, setReliabilityData] = useState<any[]>([]);
  const [evidenceTab, setEvidenceTab] = useState<"metrics" | "logs" | "traces">("metrics");
  const [logsList, setLogsList] = useState<any[]>([]);
  const [activeIncidentsCount, setActiveIncidentsCount] = useState<number>(0);
  const [lastIncidentId, setLastIncidentId] = useState<string | null>(null);

  // Update active mode, generate trend data & Weibull reliability curve
  useEffect(() => {
    const mode = FAILURE_MODES.find((m) => m.id === selectedModeId) || FAILURE_MODES[0];
    setActiveMode(mode);
    setExecutedAction(null);

    // Initial trend points for Critical Metric
    const points = [];
    let baseVal = mode.id === "memory_leak" ? 1800 : mode.id === "cpu_saturation" ? 45 : 120;
    for (let i = 0; i < 20; i++) {
      const noise = (Math.random() - 0.3) * (baseVal * 0.08);
      baseVal += (mode.id === "memory_leak" ? 70 : mode.id === "cpu_saturation" ? 2.5 : 5);
      points.push({
        time: `${i * 2}s`,
        value: Math.round(baseVal + noise),
      });
    }
    setChartData(points);

    // Weibull Survival R(t) Curve Data
    const weibullPoints = [];
    const weibullVal = parseFloat(mode.weibull.replace("%", "")) || 88.5;
    for (let t = 0; t <= 10; t++) {
      const survival = Math.max(20, Math.round(100 - (t * (100 - weibullVal) / 5) - (t * t * 0.4)));
      weibullPoints.push({
        hour: `${t}h`,
        reliability: survival,
      });
    }
    setReliabilityData(weibullPoints);

    // Initial telemetry logs
    setLogsList([
      { time: "09:14:46", level: "INFO", service: "api-gateway", msg: "HTTP 200 GET /checkout - 45ms" },
      { time: "09:14:48", level: "INFO", service: "order-svc", msg: "Received order #19482 for processing" },
      { time: "09:14:50", level: "WARN", service: "payment-svc", msg: `High resource usage detected: ${mode.metricName} at ${mode.metricValue}` },
      { time: "09:14:52", level: "ERROR", service: "payment-svc", msg: `Threshold breach: ${mode.name} hypothesis validated (confidence: ${mode.classifierConfidence}%)` },
    ]);
  }, [selectedModeId]);

  // Live 2s telemetry stream updates
  useEffect(() => {
    const interval = setInterval(() => {
      setChartData((prev) => {
        if (prev.length === 0) return prev;
        const lastVal = prev[prev.length - 1].value;
        const noise = (Math.random() - 0.3) * (lastVal * 0.05);
        const newVal = Math.round(lastVal + noise + 18);
        const nextTime = `${prev.length * 2}s`;
        return [...prev.slice(1), { time: nextTime, value: newVal }];
      });

      const now = new Date();
      const timeStr = now.toTimeString().split(" ")[0];
      const levels = ["INFO", "WARN", "ERROR"];
      const rLevel = levels[Math.floor(Math.random() * levels.length)];
      const newLog = {
        time: timeStr,
        level: rLevel,
        service: "payment-svc",
        msg: rLevel === "ERROR" 
          ? `[ALERT] ${activeMode.name} anomaly detected on node-03`
          : rLevel === "WARN"
          ? `[WARN] ${activeMode.metricName} delta rising continuously`
          : `[INFO] Telemetry pulse tick OK`
      };
      setLogsList((prev) => [newLog, ...prev.slice(0, 15)]);
    }, 2000);
    return () => clearInterval(interval);
  }, [selectedModeId, activeMode]);
  
  // Fetch active incidents count from backend API and auto-redirect to latest active failure mode page
  useEffect(() => {
    const fetchIncidents = async () => {
      try {
        const res = await fetch("http://localhost:8000/api/incidents");
        if (res.ok) {
          const data = await res.json();
          // Filter active incidents (status is not CLOSED, AUTO_RESOLVED or APPROVED_RESOLVED)
          const active = data.filter((inc: any) => 
            inc.resolution_status !== "CLOSED" && 
            inc.resolution_status !== "AUTO_RESOLVED" && 
            inc.resolution_status !== "APPROVED_RESOLVED"
          );
          setActiveIncidentsCount(active.length);

          if (active.length > 0) {
            const latest = active[0];
            if (latest.incident_id !== lastIncidentId) {
              setLastIncidentId(latest.incident_id);
              const MODE_MAP: Record<string, string> = {
                "MEMORY_LEAK": "memory_leak",
                "CPU_SATURATION": "cpu_saturation",
                "LATENCY_SPIKE": "latency_spike",
                "ERROR_STORM": "error_storm",
                "DB_SLOWDOWN": "db_slowdown",
                "DB_SLOWDOWN_CACHE_STAMPEDE": "db_slowdown",
                "CACHE_STAMPEDE": "cache_stampede",
                "QUEUE_BACKUP": "queue_backup",
                "DEPENDENCY_TIMEOUT": "dependency_timeout",
                "BAD_DEPLOY": "bad_deploy",
                "RETRY_STORM": "retry_storm",
                "DISK_IO_SATURATION": "disk_io_saturation",
                "CASCADING_FAILURE": "cascading_failure",
                "UNKNOWN": "unknown"
              };
              const fm = latest.failure_mode;
              if (fm) {
                const mappedId = MODE_MAP[fm.toUpperCase()];
                if (mappedId) {
                  setSelectedModeId(mappedId);
                }
              }
            }
          } else {
            setLastIncidentId(null);
          }
        }
      } catch (err) {
        console.error("Failed to fetch incidents", err);
      }
    };
    fetchIncidents();
    const interval = setInterval(fetchIncidents, 5000);
    return () => clearInterval(interval);
  }, [lastIncidentId]);

  const handleExecuteAction = (actionText: string) => {
    setExecutedAction(actionText);
    setTimeout(() => {
      setExecutedAction(null);
    }, 4000);
  };

  const getSeverityBadgeClass = (sev: string) => {
    switch (sev) {
      case "P1":
        return "bg-rose-100 text-rose-700 border-rose-300 shadow-sm";
      case "P2":
        return "bg-amber-100 text-amber-800 border-amber-300 shadow-sm";
      case "P3":
        return "bg-yellow-100 text-yellow-800 border-yellow-300 shadow-sm";
      default:
        return "bg-emerald-100 text-emerald-800 border-emerald-300 shadow-sm";
    }
  };

  return (
    <div className="flex h-screen bg-[#f4f5f8] text-slate-800 overflow-hidden">
      {/* Left Sidebar (Dark Navy matching reference image) */}
      <Sidebar selectedModeId={selectedModeId} onSelectMode={setSelectedModeId} />

      {/* Main Content Area (White / Light Mode Canvas) */}
      <div className="flex-1 flex flex-col min-w-0 overflow-y-auto">
        <Navbar />

        <main className="flex-1 p-6 space-y-6 bg-[#f4f5f8]">
          {/* Action Execution Banner */}
          {executedAction && (
            <div className="bg-emerald-50 border border-emerald-300 p-4 rounded-2xl text-emerald-900 flex items-center justify-between shadow-md animate-fade-in">
              <div className="flex items-center space-x-3">
                <div className="w-8 h-8 rounded-xl bg-emerald-100 flex items-center justify-center border border-emerald-300">
                  <CheckCircle2 className="w-5 h-5 text-emerald-600" />
                </div>
                <span className="text-sm font-semibold">
                  Corrective Action Triggered: <strong className="text-slate-900 font-mono">{executedAction}</strong> — Incident record updated & runbook dispatched.
                </span>
              </div>
              <span className="text-xs bg-emerald-200/80 px-3.5 py-1 rounded-full font-mono font-bold uppercase border border-emerald-400 text-emerald-800">
                Executed
              </span>
            </div>
          )}

          {/* Overall System Status Banner */}
          <div className={`p-5 rounded-2xl border transition-all duration-300 shadow-sm flex items-center justify-between ${
            activeIncidentsCount === 0 
              ? "bg-emerald-50 border-emerald-200 text-emerald-950" 
              : "bg-rose-50 border-rose-200 text-rose-950"
          }`}>
            <div className="flex items-center space-x-4">
              <div className={`w-11 h-11 rounded-xl flex items-center justify-center border shadow-xs ${
                activeIncidentsCount === 0 
                  ? "bg-emerald-100 border-emerald-300" 
                  : "bg-rose-100 border-rose-300"
              }`}>
                {activeIncidentsCount === 0 ? (
                  <ShieldCheck className="w-6 h-6 text-emerald-600" />
                ) : (
                  <AlertTriangle className="w-6 h-6 text-rose-600 animate-bounce" />
                )}
              </div>
              <div>
                <h3 className="font-extrabold text-sm tracking-tight">
                  {activeIncidentsCount === 0 ? "All Systems Healthy" : `${activeIncidentsCount} Active Incident${activeIncidentsCount > 1 ? 's' : ''} Detected`}
                </h3>
                <p className="text-xs text-slate-500 mt-0.5 font-medium">
                  {activeIncidentsCount === 0 
                    ? "Sentinel AI monitoring is active. No active incidents detected." 
                    : `Sentinel has identified ${activeIncidentsCount} active incident${activeIncidentsCount > 1 ? 's' : ''} needing attention.`}
                </p>
              </div>
            </div>
            <div className="flex items-center space-x-3">
              <span className={`text-[10px] font-extrabold uppercase px-3 py-1 rounded-full font-mono border tracking-wider ${
                activeIncidentsCount === 0 
                  ? "bg-emerald-100 border-emerald-300 text-emerald-700" 
                  : "bg-rose-100 border-rose-300 text-rose-700"
              }`}>
                {activeIncidentsCount === 0 ? "MONITORING ACTIVE" : "CRITICAL ALERT"}
              </span>
            </div>
          </div>

          {/* Row 1: Incident Summary, Diagnosis, Prediction */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Card 1: Incident Summary */}
            <div className="bg-white border border-slate-200 hover:border-slate-300 transition-all duration-300 rounded-2xl p-6 shadow-sm flex flex-col justify-between space-y-4">
              <div className="flex items-center justify-between border-b border-slate-100 pb-3.5">
                <div className="flex items-center space-x-2.5 text-indigo-600 font-bold text-base">
                  <AlertTriangle className="w-5 h-5 text-indigo-600" />
                  <span className="text-slate-900 font-bold">Incident Summary</span>
                </div>
                <span className={`px-3 py-0.5 rounded text-xs font-black border font-mono ${getSeverityBadgeClass(activeMode.severity)}`}>
                  {activeMode.severity}
                </span>
              </div>

              <div className="grid grid-cols-2 gap-3 text-xs font-mono">
                <div className="bg-slate-50 p-3 rounded-xl border border-slate-200/80">
                  <p className="text-slate-500 text-[10px] font-sans font-bold uppercase tracking-wider">EPISODE ID</p>
                  <p className="font-bold text-slate-900 mt-1 truncate text-xs">{activeMode.episodeId}</p>
                </div>
                <div className="bg-slate-50 p-3 rounded-xl border border-slate-200/80">
                  <p className="text-slate-500 text-[10px] font-sans font-bold uppercase tracking-wider">INCIDENT ID</p>
                  <p className="font-bold text-indigo-700 mt-1 text-xs">{activeMode.incidentId}</p>
                </div>
                <div className="bg-slate-50 p-3 rounded-xl border border-slate-200/80">
                  <p className="text-slate-500 text-[10px] font-sans font-bold uppercase tracking-wider">FAILURE MODE</p>
                  <p className="font-bold text-indigo-900 mt-1 text-xs">{activeMode.name}</p>
                </div>
                <div className="bg-slate-50 p-3 rounded-xl border border-slate-200/80">
                  <p className="text-slate-500 text-[10px] font-sans font-bold uppercase tracking-wider">STATUS</p>
                  <p className="font-extrabold text-emerald-600 mt-1 uppercase tracking-wide text-xs">IN PROGRESS</p>
                </div>
                <div className="col-span-2 bg-slate-50 p-3 rounded-xl border border-slate-200/80 flex justify-between items-center">
                  <span className="text-slate-500 text-[10px] font-sans font-bold uppercase tracking-wider">DETECTED TIME</span>
                  <span className="font-bold text-slate-800 text-xs">09:14:52</span>
                </div>
              </div>
            </div>

            {/* Card 2: Diagnosis */}
            <div className="bg-white border border-slate-200 hover:border-slate-300 transition-all duration-300 rounded-2xl p-6 shadow-sm flex flex-col justify-between space-y-4">
              <div className="border-b border-slate-100 pb-3.5 flex justify-between items-center">
                <div>
                  <h3 className="font-bold text-slate-900 text-base">Diagnosis</h3>
                  <p className="text-[11px] text-slate-500">Pipeline confidence & threshold checks</p>
                </div>
              </div>

              <div className="grid grid-cols-4 gap-2 text-center">
                <div className="bg-slate-50 border border-slate-200 p-3 rounded-xl">
                  <p className="text-xl font-black text-indigo-700 font-mono">{activeMode.classifierConfidence}%</p>
                  <p className="text-[9px] text-slate-500 font-bold uppercase tracking-wider mt-1 font-sans">CONFIDENCE</p>
                </div>
                <div className="bg-slate-50 border border-slate-200 p-3 rounded-xl">
                  <p className="text-xl font-black text-amber-600 font-mono">{activeMode.warnCount}</p>
                  <p className="text-[9px] text-slate-500 font-bold uppercase tracking-wider mt-1 font-sans">WARNING</p>
                </div>
                <div className="bg-slate-50 border border-slate-200 p-3 rounded-xl">
                  <p className="text-xl font-black text-rose-600 font-mono">{activeMode.criticalCount}</p>
                  <p className="text-[9px] text-slate-500 font-bold uppercase tracking-wider mt-1 font-sans">CRITICAL</p>
                </div>
                <div className="bg-slate-50 border border-slate-200 p-3 rounded-xl">
                  <p className="text-xl font-black text-cyan-700 font-mono">{activeMode.rulesMatched}</p>
                  <p className="text-[9px] text-slate-500 font-bold uppercase tracking-wider mt-1 font-sans">RULES MATCH</p>
                </div>
              </div>

              <p className="text-[11px] text-slate-600 italic pt-1 bg-slate-50 px-3 py-2 rounded-xl border border-slate-200">
                Diagnosis is based on 3 log patterns and 2 trace anomalies.
              </p>
            </div>

            {/* Card 3: Prediction */}
            <div className="bg-white border border-slate-200 hover:border-slate-300 transition-all duration-300 rounded-2xl p-6 shadow-sm flex flex-col justify-between space-y-4">
              <div className="border-b border-slate-100 pb-3.5">
                <h3 className="font-bold text-slate-900 text-base">Prediction</h3>
                <p className="text-[11px] text-slate-500">Forecasted outcome & time until failure</p>
              </div>

              <div className="space-y-3">
                <div className="flex justify-between items-center bg-slate-50 p-3 rounded-xl border border-slate-200">
                  <span className="text-xs text-slate-500 uppercase tracking-wider font-bold text-[10px]">PREDICTED FAILURE</span>
                  <span className="text-sm font-extrabold text-rose-600 font-mono">{activeMode.predictedFailure}</span>
                </div>

                <div className="flex justify-between items-center bg-rose-50 p-3 rounded-xl border border-rose-200">
                  <span className="text-xs text-rose-800 uppercase tracking-wider font-bold text-[10px]">TIME TO FAILURE</span>
                  <span className="text-base font-black text-rose-600 font-mono animate-pulse">{activeMode.ttf}</span>
                </div>

                <div className="space-y-1.5 pt-1">
                  <div className="flex justify-between text-[11px] font-mono">
                    <span className="text-slate-500 text-[10px]">FAILURE PROBABILITY</span>
                    <span className="text-indigo-700 font-bold">{activeMode.prob}%</span>
                  </div>
                  <div className="w-full bg-slate-100 rounded-full h-2.5 overflow-hidden border border-slate-200">
                    <div
                      className="bg-gradient-to-r from-indigo-500 via-purple-500 to-rose-500 h-2.5 rounded-full transition-all duration-500"
                      style={{ width: `${activeMode.prob}%` }}
                    ></div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Row 2: Evidence, Critical Metric Trend, Reliability (WEIBULL GRAPH ENHANCED IN WHITE MODE) */}
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            {/* Box 1: Evidence + Telemetry Stream Tabs (4 Cols) */}
            <div className="lg:col-span-4 bg-white border border-slate-200 rounded-2xl p-6 shadow-sm flex flex-col justify-between space-y-4">
              <div className="flex items-center justify-between border-b border-slate-100 pb-3.5">
                <div>
                  <h3 className="font-bold text-slate-900 text-base flex items-center space-x-2">
                    <CheckCircle2 className="w-5 h-5 text-indigo-600" />
                    <span>Evidence</span>
                  </h3>
                  <p className="text-[11px] text-slate-500">Supporting metrics & telemetry streams</p>
                </div>
                {/* Tab buttons */}
                <div className="flex bg-slate-100 p-1 rounded-xl border border-slate-200">
                  <button
                    onClick={() => setEvidenceTab("metrics")}
                    className={`px-2.5 py-1 rounded-lg text-[10px] font-extrabold transition-all ${
                      evidenceTab === "metrics" ? "bg-white text-indigo-700 shadow-sm border border-slate-200" : "text-slate-600 hover:text-slate-900"
                    }`}
                  >
                    Metrics
                  </button>
                  <button
                    onClick={() => setEvidenceTab("logs")}
                    className={`px-2.5 py-1 rounded-lg text-[10px] font-extrabold transition-all ${
                      evidenceTab === "logs" ? "bg-white text-indigo-700 shadow-sm border border-slate-200" : "text-slate-600 hover:text-slate-900"
                    }`}
                  >
                    Logs
                  </button>
                  <button
                    onClick={() => setEvidenceTab("traces")}
                    className={`px-2.5 py-1 rounded-lg text-[10px] font-extrabold transition-all ${
                      evidenceTab === "traces" ? "bg-white text-indigo-700 shadow-sm border border-slate-200" : "text-slate-600 hover:text-slate-900"
                    }`}
                  >
                    Traces
                  </button>
                </div>
              </div>

              {/* Metrics Tab */}
              {evidenceTab === "metrics" && (
                <div className="space-y-2 text-xs font-mono">
                  <div className="flex justify-between bg-slate-50 p-2.5 rounded-xl border border-slate-200">
                    <span className="text-slate-500 text-[10px]">CRITICAL METRIC</span>
                    <span className="text-indigo-900 font-bold">{activeMode.metricName}</span>
                  </div>
                  <div className="flex justify-between bg-slate-50 p-2.5 rounded-xl border border-slate-200">
                    <span className="text-slate-500 text-[10px]">Current Value</span>
                    <span className="text-slate-900 font-bold">{activeMode.metricValue}</span>
                  </div>
                  <div className="flex justify-between bg-slate-50 p-2.5 rounded-xl border border-slate-200">
                    <span className="text-slate-500 text-[10px]">Warn Count</span>
                    <span className="text-amber-700 font-bold">{activeMode.warnCount}</span>
                  </div>
                  <div className="flex justify-between bg-slate-50 p-2.5 rounded-xl border border-slate-200">
                    <span className="text-slate-500 text-[10px]">Critical Count</span>
                    <span className="text-rose-600 font-bold">{activeMode.criticalCount}</span>
                  </div>
                  <div className="flex justify-between bg-slate-50 p-2.5 rounded-xl border border-slate-200">
                    <span className="text-slate-500 text-[10px]">Blast Size</span>
                    <span className="text-cyan-700 font-bold">{activeMode.blastSize}</span>
                  </div>
                  <div className="flex justify-between bg-slate-50 p-2.5 rounded-xl border border-slate-200">
                    <span className="text-slate-500 text-[10px]">Data Stream Continuous</span>
                    <span className="text-emerald-700 font-bold">{activeMode.dataStreamPct}%</span>
                  </div>
                </div>
              )}

              {/* Logs Tab */}
              {evidenceTab === "logs" && (
                <div className="bg-slate-900 p-3 rounded-xl font-mono text-[11px] h-52 overflow-y-auto space-y-1.5 border border-slate-800 text-slate-100">
                  {logsList.map((log, i) => (
                    <div key={i} className="flex space-x-2 border-b border-slate-800/80 pb-1">
                      <span className="text-slate-400 text-[10px]">{log.time}</span>
                      <span className={log.level === "ERROR" ? "text-rose-400 font-bold" : log.level === "WARN" ? "text-amber-400 font-bold" : "text-slate-300"}>
                        [{log.level}]
                      </span>
                      <span className="text-indigo-300 text-[10px]">{log.service}:</span>
                      <span className="text-slate-200 truncate">{log.msg}</span>
                    </div>
                  ))}
                </div>
              )}

              {/* Traces Tab */}
              {evidenceTab === "traces" && (
                <div className="bg-slate-900 p-3 rounded-xl font-mono text-[11px] space-y-2 border border-slate-800 text-slate-100">
                  <p className="text-[10px] text-slate-400 font-sans border-b border-slate-800 pb-1">Trace ID: <span className="text-cyan-400 font-mono">tr_8a92f1b402e</span></p>
                  <div className="space-y-1.5">
                    <div className="flex justify-between bg-slate-800/50 p-1.5 rounded text-[10px]">
                      <span className="text-slate-300">1. frontend</span>
                      <span className="text-emerald-400">15ms [OK]</span>
                    </div>
                    <div className="flex justify-between bg-slate-800/50 p-1.5 rounded text-[10px] pl-3">
                      <span className="text-slate-300">└── api-gateway</span>
                      <span className="text-emerald-400">25ms [OK]</span>
                    </div>
                    <div className="flex justify-between bg-slate-800/50 p-1.5 rounded text-[10px] pl-6">
                      <span className="text-slate-300">└── order-svc</span>
                      <span className="text-emerald-400">35ms [OK]</span>
                    </div>
                    <div className="flex justify-between bg-rose-500/20 border border-rose-500/40 p-1.5 rounded text-[10px] pl-9">
                      <span className="text-rose-300 font-bold">└── payment-svc</span>
                      <span className="text-rose-400 font-bold">1,840ms [FAIL]</span>
                    </div>
                  </div>
                </div>
              )}
            </div>

            {/* Box 2: Critical Metric Trend Graph (4 Cols) */}
            <div className="lg:col-span-4 bg-white border border-slate-200 rounded-2xl p-6 shadow-sm flex flex-col justify-between space-y-4">
              <div className="flex items-center justify-between border-b border-slate-100 pb-3.5">
                <div>
                  <h3 className="font-bold text-slate-900 text-base flex items-center space-x-2">
                    <TrendingUp className="w-5 h-5 text-indigo-600" />
                    <span>Critical Metric Trend</span>
                  </h3>
                  <p className="text-[11px] text-slate-500">This graph exhibits continuous linear heap growth</p>
                </div>
              </div>

              {/* Status bar */}
              <div className="bg-slate-50 border border-slate-200 px-3.5 py-2 rounded-xl flex items-center justify-between text-xs font-mono">
                <span className="text-slate-500 text-[10px]">METRIC: <strong className="text-indigo-700">{activeMode.metricName}</strong></span>
                <span className="text-slate-500 text-[10px]">VAL: <strong className="text-slate-900">{activeMode.metricValue}</strong></span>
                <span className="text-slate-500 text-[10px]">TREND: <strong className="text-amber-700">{activeMode.metricTrend}</strong></span>
              </div>

              {/* Area Chart Container */}
              <div className="h-56 w-full pt-2">
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={chartData}>
                    <defs>
                      <linearGradient id="metricGradient" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#6366f1" stopOpacity={0.4} />
                        <stop offset="95%" stopColor="#6366f1" stopOpacity={0.0} />
                      </linearGradient>
                    </defs>
                    <XAxis dataKey="time" stroke="#64748b" tick={{ fontSize: 10 }} />
                    <YAxis stroke="#64748b" tick={{ fontSize: 10 }} domain={['dataMin - 10', 'dataMax + 20']} />
                    <Tooltip
                      contentStyle={{
                        backgroundColor: "#ffffff",
                        borderColor: "#cbd5e1",
                        borderRadius: "12px",
                        color: "#0f172a",
                        fontSize: "12px",
                        boxShadow: "0 4px 6px -1px rgba(0, 0, 0, 0.1)"
                      }}
                    />
                    <Area
                      type="monotone"
                      dataKey="value"
                      stroke="#4f46e5"
                      strokeWidth={3}
                      fillOpacity={1}
                      fill="url(#metricGradient)"
                    />
                  </AreaChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Box 3: Reliability & WEIBULL SURVIVAL GRAPH ENHANCED (4 Cols) */}
            <div className="lg:col-span-4 bg-white border border-slate-200 rounded-2xl p-6 shadow-sm flex flex-col justify-between space-y-4">
              <div className="flex items-center justify-between border-b border-slate-100 pb-3.5">
                <div>
                  <h3 className="font-bold text-slate-900 text-base flex items-center space-x-2">
                    <ShieldCheck className="w-5 h-5 text-purple-600" />
                    <span>Reliability Analysis</span>
                  </h3>
                  <p className="text-[11px] text-slate-500">Historical health & Weibull survival R(t)</p>
                </div>
                <span className="text-[10px] font-mono font-bold bg-purple-100 text-purple-800 px-2 py-0.5 rounded border border-purple-300">
                  R(t) Model
                </span>
              </div>

              {/* WEIBULL RELIABILITY SURVIVAL CHART IN LIGHT MODE */}
              <div className="h-32 w-full bg-slate-50 p-2 rounded-xl border border-slate-200">
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={reliabilityData}>
                    <defs>
                      <linearGradient id="weibullGradient" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#a855f7" stopOpacity={0.4} />
                        <stop offset="95%" stopColor="#a855f7" stopOpacity={0.0} />
                      </linearGradient>
                    </defs>
                    <XAxis dataKey="hour" stroke="#64748b" tick={{ fontSize: 9 }} />
                    <YAxis stroke="#64748b" tick={{ fontSize: 9 }} domain={[0, 100]} />
                    <Tooltip
                      contentStyle={{
                        backgroundColor: "#ffffff",
                        borderColor: "#a855f7",
                        borderRadius: "10px",
                        color: "#0f172a",
                        fontSize: "11px",
                      }}
                    />
                    <Area
                      type="monotone"
                      dataKey="reliability"
                      stroke="#9333ea"
                      strokeWidth={2.5}
                      fillOpacity={1}
                      fill="url(#weibullGradient)"
                    />
                  </AreaChart>
                </ResponsiveContainer>
              </div>

              {/* Progress meters for MTBF, MTTR, Weibull Confidence */}
              <div className="space-y-3 pt-1">
                <div className="space-y-1">
                  <div className="flex justify-between text-xs font-mono">
                    <span className="text-slate-500 font-sans text-[11px]">MTBF</span>
                    <span className="text-cyan-700 font-extrabold">{activeMode.mtbf}</span>
                  </div>
                  <div className="w-full bg-slate-100 rounded-full h-2 overflow-hidden border border-slate-200">
                    <div className="bg-cyan-500 h-2 rounded-full" style={{ width: activeMode.mtbf }}></div>
                  </div>
                </div>

                <div className="space-y-1">
                  <div className="flex justify-between text-xs font-mono">
                    <span className="text-slate-500 font-sans text-[11px]">MTTR</span>
                    <span className="text-amber-700 font-extrabold">{activeMode.mttr}</span>
                  </div>
                  <div className="w-full bg-slate-100 rounded-full h-2 overflow-hidden border border-slate-200">
                    <div className="bg-amber-500 h-2 rounded-full" style={{ width: "65%" }}></div>
                  </div>
                </div>

                <div className="space-y-1">
                  <div className="flex justify-between text-xs font-mono">
                    <span className="text-slate-500 font-sans text-[11px]">Weibull Confidence</span>
                    <span className="text-purple-700 font-extrabold">{activeMode.weibull}</span>
                  </div>
                  <div className="w-full bg-slate-100 rounded-full h-2 overflow-hidden border border-slate-200">
                    <div className="bg-purple-500 h-2 rounded-full" style={{ width: activeMode.weibull }}></div>
                  </div>
                </div>
              </div>

              {/* State Badge */}
              <div className="pt-2 border-t border-slate-100 flex justify-between items-center bg-slate-50 p-2.5 rounded-xl border border-slate-200">
                <span className="text-[11px] text-slate-600 font-sans font-bold">RELIABILITY STATE</span>
                <span className="text-xs font-black text-amber-800 uppercase tracking-wider px-2.5 py-0.5 rounded bg-amber-100 border border-amber-300">
                  {activeMode.reliabilityState}
                </span>
              </div>
            </div>
          </div>

          {/* Row 3: Recommended Resolution */}
          <div className="bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-4">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3.5">
              <div>
                <h3 className="font-bold text-slate-900 text-base flex items-center space-x-2">
                  <Zap className="w-5 h-5 text-indigo-600" />
                  <span>Recommended Resolution</span>
                </h3>
                <p className="text-[11px] text-slate-500">Suggested corrective actions & automated runbooks</p>
              </div>
            </div>

            {/* Grid of 6 Action Pill Buttons matching reference screenshot */}
            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-3">
              {activeMode.runbooks.map((action, idx) => (
                <button
                  key={idx}
                  onClick={() => handleExecuteAction(`[${idx + 1}] ${action}`)}
                  className="flex items-center space-x-2 bg-[#EEF2FF] hover:bg-[#E0E7FF] border border-[#C7D2FE] px-3.5 py-3 rounded-xl text-xs font-bold text-indigo-900 transition-all shadow-xs active:scale-95 group text-left"
                >
                  <span className="w-5 h-5 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-mono text-[10px] font-black flex-shrink-0 transition">
                    {idx + 1}
                  </span>
                  <span className="truncate">{action}</span>
                </button>
              ))}
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
