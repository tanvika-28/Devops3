"use client";
import React from "react";
import { Cpu, GitBranch, ShieldCheck } from "lucide-react";

export default function IntelligencePage() {
  const expertVotes = [
    { mode: "Memory Expert (MEMORY_LEAK)", score: 0.88, isWinner: true },
    { mode: "Cpu Expert (CPU_SATURATION)", score: 0.12, isWinner: false },
    { mode: "Db Expert (DB_SLOWDOWN)", score: 0.05, isWinner: false },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-white tracking-tight">Failure Intelligence & Expert Voting</h1>
        <p className="text-sm text-slate-400">Multi-Agent consensus voting results and causal service topology graph.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Expert Voting Card */}
        <div className="bg-[#111827] border border-[#1E293B] rounded-2xl p-6 shadow-xl space-y-4">
          <div className="flex items-center space-x-2 text-cyan-400 font-semibold border-b border-[#1E293B] pb-3">
            <Cpu className="w-5 h-5" />
            <span>Parallel Expert Agent Voting</span>
          </div>

          <div className="space-y-4">
            {expertVotes.map((exp, idx) => (
              <div key={idx} className="space-y-1">
                <div className="flex justify-between text-xs font-semibold">
                  <span className={exp.isWinner ? "text-cyan-400 font-bold" : "text-slate-400"}>
                    {exp.mode} {exp.isWinner && "★ WINNER"}
                  </span>
                  <span className="text-slate-300 font-mono">{(exp.score * 100).toFixed(0)}%</span>
                </div>
                <div className="w-full bg-[#0F172A] rounded-full h-3 overflow-hidden border border-slate-800">
                  <div
                    className={`h-3 rounded-full transition-all ${
                      exp.isWinner ? "bg-gradient-to-r from-cyan-500 to-indigo-500" : "bg-slate-700"
                    }`}
                    style={{ width: `${exp.score * 100}%` }}
                  ></div>
                </div>
              </div>
            ))}
          </div>

          <div className="bg-[#0F172A] p-4 rounded-xl border border-cyan-500/30 text-xs space-y-1">
            <p className="text-cyan-400 font-semibold">Evidence Fusion Result:</p>
            <p className="text-slate-300 font-mono">Confirmed Diagnosis: MEMORY_LEAK (88% confidence)</p>
          </div>
        </div>

        {/* Dependency Topology Graph Card */}
        <div className="bg-[#111827] border border-[#1E293B] rounded-2xl p-6 shadow-xl space-y-4">
          <div className="flex items-center space-x-2 text-indigo-400 font-semibold border-b border-[#1E293B] pb-3">
            <GitBranch className="w-5 h-5" />
            <span>Service Topology Root Cause Map</span>
          </div>

          <div className="bg-[#090D16] p-6 rounded-xl border border-slate-800 flex flex-col items-center space-y-4 text-xs font-mono">
            <div className="flex items-center space-x-2">
              <span className="px-3 py-1.5 rounded-lg bg-slate-800 border border-slate-700 text-slate-300">frontend</span>
              <span className="text-slate-600">→</span>
              <span className="px-3 py-1.5 rounded-lg bg-slate-800 border border-slate-700 text-slate-300">api-gateway</span>
            </div>
            <span className="text-slate-600">↓</span>
            <div className="flex items-center space-x-2">
              <span className="px-3 py-1.5 rounded-lg bg-amber-500/20 border border-amber-500/50 text-amber-300">order-svc</span>
              <span className="text-slate-600">→</span>
              <span className="px-3 py-1.5 rounded-lg bg-rose-500/20 border border-rose-500/50 text-rose-300 font-bold animate-pulse">
                payment-svc (🔴 ROOT CAUSE)
              </span>
            </div>
            <span className="text-slate-600">↓</span>
            <span className="px-3 py-1.5 rounded-lg bg-slate-800 border border-slate-700 text-slate-400">database</span>
          </div>
        </div>
      </div>
    </div>
  );
}
