"use client";
import React, { useEffect, useState } from "react";
import { AlertTriangle, Check, X, ShieldCheck } from "lucide-react";

export default function IncidentsPage() {
  const [incidents, setIncidents] = useState<any[]>([]);

  const fetchIncidents = async () => {
    try {
      const res = await fetch("http://localhost:8000/api/incidents");
      if (res.ok) {
        const json = await res.json();
        setIncidents(json);
      }
    } catch (e) {
      setIncidents([
        {
          incident_id: "INC-853512B6",
          failure_mode: "MEMORY_LEAK",
          root_cause_service: "payment-svc",
          severity: "P1",
          resolution_status: "PENDING_HUMAN_REVIEW",
          selected_runbook: "knowledge_base/runbooks/memory_leak.sh",
        },
      ]);
    }
  };

  useEffect(() => {
    fetchIncidents();
  }, []);

  const handleAction = async (id: str, action: "approve" | "reject") => {
    try {
      await fetch(`http://localhost:8000/api/incidents/${id}/${action}`, { method: "POST" });
      fetchIncidents();
    } catch (e) {
      console.log("Action updated locally");
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-white tracking-tight">Incidents Hub & Human Gate</h1>
        <p className="text-sm text-slate-400">Review pending incidents, evidence bundles, and execute remediation runbooks.</p>
      </div>

      <div className="bg-[#111827] border border-[#1E293B] rounded-2xl overflow-hidden shadow-xl">
        <table className="w-full text-left text-sm text-slate-300">
          <thead className="bg-[#0F172A] text-xs uppercase text-slate-400 font-semibold border-b border-[#1E293B]">
            <tr>
              <th className="p-4">Incident ID</th>
              <th className="p-4">Failure Mode</th>
              <th className="p-4">Root Cause Service</th>
              <th className="p-4">Severity</th>
              <th className="p-4">Status</th>
              <th className="p-4">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-[#1E293B]">
            {incidents.map((inc) => (
              <tr key={inc.incident_id} className="hover:bg-slate-800/40 transition">
                <td className="p-4 font-mono font-bold text-cyan-400">{inc.incident_id}</td>
                <td className="p-4 font-semibold text-white">{inc.failure_mode}</td>
                <td className="p-4 font-mono text-slate-300">{inc.root_cause_service}</td>
                <td className="p-4">
                  <span className="px-2.5 py-1 rounded-full text-xs font-bold bg-rose-500/20 text-rose-400 border border-rose-500/40">
                    {inc.severity}
                  </span>
                </td>
                <td className="p-4 text-xs font-mono text-amber-400">{inc.resolution_status}</td>
                <td className="p-4 flex space-x-2">
                  <button
                    onClick={() => handleAction(inc.incident_id, "approve")}
                    className="flex items-center space-x-1 px-3 py-1.5 rounded-lg bg-emerald-500/20 hover:bg-emerald-500/30 text-emerald-400 border border-emerald-500/40 text-xs font-medium transition"
                  >
                    <Check className="w-3.5 h-3.5" />
                    <span>Approve</span>
                  </button>
                  <button
                    onClick={() => handleAction(inc.incident_id, "reject")}
                    className="flex items-center space-x-1 px-3 py-1.5 rounded-lg bg-rose-500/20 hover:bg-rose-500/30 text-rose-400 border border-rose-500/40 text-xs font-medium transition"
                  >
                    <X className="w-3.5 h-3.5" />
                    <span>Reject</span>
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
