import React from "react";
import "@/app/globals.css";

export const metadata = {
  title: "SENTINEL — AIOps Incident Detection Dashboard",
  description: "Real-time Failure Classification & Forecasting Dashboard",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="bg-[#f4f5f8] text-slate-800 font-sans h-screen overflow-hidden antialiased">
        {children}
      </body>
    </html>
  );
}
