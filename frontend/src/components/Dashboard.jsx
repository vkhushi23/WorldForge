export default function Dashboard({ stepCount, latencyMs, fps, worldState, lastAction }) {
  return (
    <section style={{ background: "rgba(22, 27, 34, 0.85)", border: "1px solid #30363d", borderRadius: "14px", padding: "16px" }}>
      <h2 style={{ margin: "0 0 10px", fontSize: "1rem" }}>4. Performance & State Dashboard</h2>
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "10px", fontSize: "0.85rem" }}>
        <div style={{ background: "#0d1117", padding: "10px", borderRadius: "8px", border: "1px solid #21262d" }}>
          <div style={{ color: "#8b949e", fontSize: "0.75rem" }}>Generated Steps</div>
          <div style={{ fontWeight: 700, fontSize: "1.05rem" }}>{stepCount}</div>
        </div>
        <div style={{ background: "#0d1117", padding: "10px", borderRadius: "8px", border: "1px solid #21262d" }}>
          <div style={{ color: "#8b949e", fontSize: "0.75rem" }}>Latency / Est. FPS</div>
          <div style={{ fontWeight: 700, fontSize: "1.05rem" }}>{latencyMs} ms ({fps} FPS)</div>
        </div>
        <div style={{ background: "#0d1117", padding: "10px", borderRadius: "8px", border: "1px solid #21262d" }}>
          <div style={{ color: "#8b949e", fontSize: "0.75rem" }}>Position (X, Y)</div>
          <div style={{ fontWeight: 600 }}>({worldState.x}, {worldState.y})</div>
        </div>
        <div style={{ background: "#0d1117", padding: "10px", borderRadius: "8px", border: "1px solid #21262d" }}>
          <div style={{ color: "#8b949e", fontSize: "0.75rem" }}>Yaw / Zoom</div>
          <div style={{ fontWeight: 600 }}>{worldState.yaw}° / {worldState.zoom}x</div>
        </div>
      </div>
      <div style={{ marginTop: "10px", fontSize: "0.78rem", color: "#8b949e" }}>
        Active Action Conditioning: <span style={{ color: "#79c0ff" }}>{lastAction}</span>
      </div>
    </section>
  );
}