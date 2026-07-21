"use client";
import React from "react";
import { FileText, Download, CheckCircle } from "lucide-react";

export default function PostmortemPage() {
  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight">Postmortem Incident Reports</h1>
          <p className="text-sm text-slate-400">Automated diagnostic summary, timeline, and corrective actions.</p>
        </div>
      </div>

      <div className="bg-[#111827] border border-[#1E293B] rounded-2xl p-8 shadow-xl space-y-6 max-w-4xl">
        <div className="border-b border-[#1E293B] pb-4 flex justify-between items-start">
          <div>
            <span className="px-3 py-1 rounded-full text-xs font-bold bg-rose-500/20 text-rose-400 border border-rose-500/40">
              P1 CRITICAL
            </span>
            <h2 className="text-xl font-bold text-white mt-3">Postmortem: MEMORY_LEAK on payment-svc</h2>
            <p className="text-xs text-slate-400 font-mono mt-1">Incident ID: INC-853512B6 • Date: July 20, 2026</p>
          </div>
        </div>

        <div className="space-y-3 text-sm text-slate-300">
          <h3 className="font-bold text-white text-base">1. Root Cause Summary</h3>
          <p className="bg-[#0F172A] p-4 rounded-xl border border-[#1E293B] leading-relaxed text-slate-300">
            An anomaly of type <strong className="text-cyan-400">MEMORY_LEAK</strong> originated in the{" "}
            <strong className="text-indigo-400">payment-svc</strong> microservice. Monotonic heap growth and elevated GC pauses
            triggered memory exhaustion reaching 88% capacity. Downstream blast radius affected checkout throughput.
          </p>

          <h3 className="font-bold text-white text-base pt-2">2. Remediation Executed</h3>
          <div className="bg-[#0F172A] p-4 rounded-xl border border-emerald-500/30 flex items-center space-x-3 text-emerald-400 font-mono text-xs">
            <CheckCircle className="w-5 h-5 flex-shrink-0" />
            <span>Runbook: knowledge_base/runbooks/memory_leak.sh (kubectl rollout restart deploy/payment-svc)</span>
          </div>

          <h3 className="font-bold text-white text-base pt-2">3. Incident Sequence Timeline</h3>
          <div className="bg-[#090D16] p-4 rounded-xl border border-slate-800 space-y-2 font-mono text-xs text-slate-400">
            <p><span className="text-cyan-400">00:00:00</span> — Telemetry anomaly detected by collect_node</p>
            <p><span className="text-cyan-400">00:00:02</span> — Classifier predicted MEMORY_LEAK (88% confidence)</p>
            <p><span className="text-cyan-400">00:00:04</span> — NetworkX dependency graph pinpointed root cause: payment-svc</p>
            <p><span className="text-cyan-400">00:00:06</span> — Primary On-Call SRE paged via roster table</p>
          </div>
        </div>
      </div>
    </div>
  );
}
