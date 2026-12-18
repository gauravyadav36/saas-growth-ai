// Next.js dashboard skeleton. Reads the real API; if the API is down it
// says so — it never fabricates business data. Routes per spec section 11:
// /dashboard /agents /agents/[agent_id] /departments /skills /workflows
// /tasks /memory /tools /integrations /experiments /analytics /revenue
// /approvals /audit-logs /settings  (add a page folder per route)
const API = process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

async function get(path: string) {
  try {
    const r = await fetch(`${API}${path}`, { cache: "no-store" });
    return r.ok ? await r.json() : null;
  } catch {
    return null;
  }
}

export default async function Dashboard() {
  const health = await get("/health");
  const agents = await get("/agents");
  if (!health) {
    return <main><h1>SaaS Growth AI</h1>
      <p>API not reachable at {API}. Start it: PYTHONPATH=src python3 -m saas_growth.cli serve</p></main>;
  }
  return (
    <main>
      <h1>SaaS Growth AI — 30 agents, 6 departments</h1>
      <p>{health.agents} agents · {health.skills} skills · registry errors: {health.registry_errors.length}</p>
      <ul>
        {(agents?.agents ?? []).map((a: any) => (
          <li key={a.id}><strong>{a.id} {a.name}</strong> [{a.department}] — {a.skills.join(", ")}</li>
        ))}
      </ul>
      <p>Mock integrations are labelled mock in /integrations. Approvals queue: /approvals.</p>
    </main>
  );
}
