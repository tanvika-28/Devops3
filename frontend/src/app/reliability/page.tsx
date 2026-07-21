"use client";
import React from "react";
import { PieChart, TrendingUp, Clock } from "lucide-react";

export default function ReliabilityPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-white tracking-tight">System Reliability & Weibull Analytics</h1>
        <p className="text-sm text-slate-400">Mean Time Between Failures (MTBF) and Mean Time To Recovery (MTTR) analytics.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-[#111827] border border-[#1E293B] rounded-2xl p-6 shadow-xl space-y-2">
          <p className="text-xs text-slate-400 font-semibold uppercase">Platform Availability SLA</p>
          <p className="text-3xl font-extrabold text-emerald-400">99.94%</p>
          <p className="text-xs text-slate-500">Target SLA: 99.90%</p>
        </div>

        <div className="bg-[#111827] border border-[#1E293B] rounded-2xl p-6 shadow-xl space-y-2">
          <p className="text-xs text-slate-400 font-semibold uppercase">Overall MTBF</p>
          <p className="text-3xl font-extrabold text-cyan-400">148.5 hrs</p>
          <p className="text-xs text-slate-500">Mean time between failures</p>
        </div>

        <div className="bg-[#111827] border border-[#1E293B] rounded-2xl p-6 shadow-xl space-y-2">
          <p className="text-xs text-slate-400 font-semibold uppercase">Overall MTTR</p>
          <p className="text-3xl font-extrabold text-indigo-400">21 mins</p>
          <p className="text-xs text-slate-500">Mean time to recovery</p>
        </div>
      </div>
    </div>
  );
}
