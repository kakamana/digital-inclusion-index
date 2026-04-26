"use client";

import { useState } from "react";

const API = process.env.NEXT_PUBLIC_API ?? "http://localhost:8000";

const COUNTRIES = [
  "BGD","KEN","NGA","ETH","UGA","TZA","ZWE","ZMB","GHA","CIV",
  "EGY","MAR","DZA","TUN","JOR","LBN","PAK","IDN","PHL","VNM",
];

type Resp = {
  composite: number;
  sub_indices: Record<string, number>;
  peer_comparison: { country: string; composite: number }[];
  gap_to_frontier: number;
  disclaimer: string;
};

export default function Home() {
  const [country, setCountry] = useState("KEN");
  const [resp, setResp] = useState<Resp | null>(null);
  const [loading, setLoading] = useState(false);

  async function run() {
    setLoading(true);
    const r = await fetch(`${API}/index`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ country }),
    });
    setResp(await r.json());
    setLoading(false);
  }

  return (
    <main className="min-h-screen p-8 max-w-3xl mx-auto">
      <h1 className="text-3xl font-bold">Digital-Inclusion Index</h1>
      <p className="opacity-70 mb-6">Pick a country; see composite, sub-index breakdown, peer cohort, and gap to frontier.</p>

      <section className="rounded-2xl border p-4 mb-4">
        <label className="text-xs flex flex-col">
          country
          <select className="border rounded px-2 py-1 mt-1 max-w-xs" value={country} onChange={(e) => setCountry(e.target.value)}>
            {COUNTRIES.map((c) => <option key={c}>{c}</option>)}
          </select>
        </label>
      </section>

      <button onClick={run} disabled={loading} className="rounded-xl px-4 py-2 bg-indigo-700 text-white disabled:opacity-50">
        {loading ? "Computing..." : "Compute index"}
      </button>

      {resp && (
        <>
          <div className="mt-8 grid grid-cols-2 gap-4">
            <Stat label="Composite" value={resp.composite.toFixed(3)} />
            <Stat label="Gap to frontier" value={resp.gap_to_frontier.toFixed(3)} />
          </div>

          <div className="mt-6 rounded-2xl border p-4 bg-white">
            <div className="text-xs uppercase opacity-60 mb-2">Sub-indices</div>
            <div className="space-y-1 text-xs">
              {Object.entries(resp.sub_indices).map(([k, v]) => (
                <div key={k} className="flex items-center gap-2">
                  <div className="w-32">{k.replace("sub_", "")}</div>
                  <div className="flex-1 bg-gray-100 rounded h-3 overflow-hidden">
                    <div style={{ width: `${(v as number) * 100}%`, background: "#6366f1" }} className="h-3" />
                  </div>
                  <div className="w-12 text-right">{(v as number).toFixed(2)}</div>
                </div>
              ))}
            </div>
          </div>

          <div className="mt-6 rounded-2xl border p-4 bg-white">
            <div className="text-xs uppercase opacity-60 mb-2">Peer comparison</div>
            <table className="text-xs w-full">
              <thead><tr><th className="text-left">country</th><th className="text-right">composite</th></tr></thead>
              <tbody>
                {resp.peer_comparison.map((p) => (
                  <tr key={p.country} className="border-t">
                    <td>{p.country}</td>
                    <td className="text-right">{p.composite.toFixed(3)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <p className="mt-6 text-xs opacity-60 italic">{resp.disclaimer}</p>
        </>
      )}
    </main>
  );
}

function Stat({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-2xl border p-4 bg-white">
      <div className="text-xs uppercase tracking-wide opacity-60">{label}</div>
      <div className="text-2xl font-semibold mt-1">{value}</div>
    </div>
  );
}
