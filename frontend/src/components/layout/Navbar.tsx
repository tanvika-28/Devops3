"use client";
import React, { useEffect, useState } from "react";
import { Sparkles, Clock } from "lucide-react";

export function Navbar() {
  const [timeStr, setTimeStr] = useState<string>("");

  useEffect(() => {
    const updateClock = () => {
      const now = new Date();
      setTimeStr(now.toTimeString().split(" ")[0]);
    };
    updateClock();
    const interval = setInterval(updateClock, 1000);
    return () => clearInterval(interval);
  }, []);

  return (
    <header className="h-20 bg-[#181a29] border-b border-[#292c44] px-8 flex items-center justify-between text-white flex-shrink-0">
      <div>
        <h1 className="text-xl font-bold text-white tracking-tight flex items-center space-x-2">
          <span>AIOps Incident Detection Dashboard</span>
        </h1>
        <p className="text-xs text-slate-300 font-medium tracking-wide mt-0.5">
          Real-time Failure Classification & Forecasting
        </p>
      </div>

      <div className="flex items-center space-x-4">
        {/* AI Monitoring Active Badge */}
        <div className="flex items-center space-x-2 bg-emerald-500/20 border border-emerald-400/40 px-4 py-1.5 rounded-full text-xs font-bold text-emerald-300 shadow-sm">
          <span className="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span>
          <Sparkles className="w-4 h-4 text-emerald-400" />
          <span className="uppercase tracking-wider text-[11px]">AI Monitoring Active</span>
        </div>

        {/* Live Clock */}
        <div className="flex items-center space-x-2 bg-[#252840] border border-[#373b5e] px-4 py-1.5 rounded-xl text-xs font-mono font-bold text-white shadow-inner">
          <Clock className="w-4 h-4 text-cyan-400" />
          <span className="tracking-widest">{timeStr || "09:28:57"}</span>
        </div>
      </div>
    </header>
  );
}
