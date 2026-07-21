"use client";
import React from "react";
import { ShieldCheck, UserCheck, PhoneCall } from "lucide-react";

export default function RoutingPage() {
  const roster = [
    { role: "Primary On-Call SRE", name: "Alex Mercer", email: "sre-lead@devops.org", status: "Active" },
    { role: "Incident Commander", name: "Sarah Connor", email: "commander@devops.org", status: "Active" },
    { role: "Platform Engineer", name: "David Zhang", email: "platform@devops.org", status: "Active" },
    { role: "Database Administrator", name: "Marcus Vance", email: "dba@devops.org", status: "Standby" },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-white tracking-tight">Escalation Routing & On-Call Roster</h1>
        <p className="text-sm text-slate-400">Deterministic incident routing tables and on-call engineer contacts.</p>
      </div>

      <div className="bg-[#111827] border border-[#1E293B] rounded-2xl p-6 shadow-xl space-y-4">
        <div className="flex items-center space-x-2 text-cyan-400 font-semibold border-b border-[#1E293B] pb-3">
          <UserCheck className="w-5 h-5" />
          <span>Active On-Call Roster</span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {roster.map((r, i) => (
            <div key={i} className="bg-[#0F172A] p-4 rounded-xl border border-[#1E293B] flex justify-between items-center">
              <div>
                <p className="text-xs text-cyan-400 font-mono font-semibold">{r.role}</p>
                <p className="text-sm font-bold text-white mt-1">{r.name}</p>
                <p className="text-xs text-slate-400 font-mono mt-0.5">{r.email}</p>
              </div>
              <span className="px-2.5 py-1 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-400 border border-emerald-500/40">
                {r.status}
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
