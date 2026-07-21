"use client";
import React, { useEffect, useState } from "react";
import { Activity, Terminal, GitFork } from "lucide-react";

export default function TelemetryPage() {
  const [metrics, setMetrics] = useState<any>({
    cpu_utilization: 42.5,
    memory_utilization: 0.65,
    heap_mb: 420.0,
    gc_pause_p99: 45.0,
    p99_latency: 120.0,
    thread_pool_queue: 12,
  });

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-white tracking-tight">Live Telemetry Stream</h1>
        <p className="text-sm text-slate-400">2-second interval metrics, structured logs, and distributed trace spans.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Metric Panel */}
        <div className="bg-[#111827] border border-[#1E293B] rounded-2xl p-6 shadow-xl col-span-1 space-y-4">
          <div className="flex items-center space-x-2 text-cyan-400 font-semibold border-b border-[#1E293B] pb-3">
            <Activity className="w-5 h-5" />
            <span>Metrics Panel</span>
          </div>
          <div className="space-y-3 font-mono text-sm">
            <div className="flex justify-between bg-[#0F172A] p-3 rounded-lg border border-[#1E293B]">
              <span className="text-slate-400">CPU Utilization</span>
              <span className="text-cyan-400 font-bold">{metrics.cpu_utilization}%</span>
            </div>
            <div className="flex justify-between bg-[#0F172A] p-3 rounded-lg border border-[#1E293B]">
              <span className="text-slate-400">Memory Utilization</span>
              <span className="text-amber-400 font-bold">{(metrics.memory_utilization * 100).toFixed(1)}%</span>
            </div>
            <div className="flex justify-between bg-[#0F172A] p-3 rounded-lg border border-[#1E293B]">
              <span className="text-slate-400">Heap Allocation</span>
              <span className="text-indigo-400 font-bold">{metrics.heap_mb} MB</span>
            </div>
            <div className="flex justify-between bg-[#0F172A] p-3 rounded-lg border border-[#1E293B]">
              <span className="text-slate-400">P99 Latency</span>
              <span className="text-rose-400 font-bold">{metrics.p99_latency} ms</span>
            </div>
          </div>
        </div>

        {/* Log Stream */}
        <div className="bg-[#111827] border border-[#1E293B] rounded-2xl p-6 shadow-xl col-span-2 space-y-4">
          <div className="flex items-center space-x-2 text-emerald-400 font-semibold border-b border-[#1E293B] pb-3">
            <Terminal className="w-5 h-5" />
            <span>Live Log Stream</span>
          </div>
          <div className="bg-[#090D16] p-4 rounded-xl font-mono text-xs text-slate-300 h-64 overflow-y-auto space-y-2 border border-slate-800">
            <p className="text-slate-500">[12:00:00] [INFO] payment-svc: Health check status OK</p>
            <p className="text-amber-400">[12:00:02] [WARN] payment-svc: GC pause 120ms - heap at 65%</p>
            <p className="text-slate-400">[12:00:04] [INFO] order-svc: Processed 45 order checkout requests</p>
            <p className="text-rose-400">[12:00:06] [ERROR] payment-svc: Heap usage approaching threshold (2450MB / 3800MB)</p>
          </div>
        </div>
      </div>
    </div>
  );
}
