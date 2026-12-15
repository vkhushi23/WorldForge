export default function Simulation({ frameUrl, history, loading, lastAction }) {
  return (
    <section style={{ background: "rgba(22, 27, 34, 0.85)", border: "1px solid #30363d", borderRadius: "14px", padding: "18px", display: "flex", flexDirection: "column", gap: "14px" }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <h2 style={{ margin: 0, fontSize: "1.05rem" }}>3. Interactive World Simulation</h2>
        <span style={{ fontSize: "0.82rem", color: "#79c0ff" }}>
          {loading ? `Generating (${lastAction})...` : "Ready"}
        </span>
      </div>

      <div
        style={{
          aspectRatio: "16 / 9",
          width: "100%",
          background: "#0d1117",
          borderRadius: "12px",
          border: "1px solid #30363d",
          overflow: "hidden",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        {frameUrl ? (
          <img
            src={`${frameUrl}?t=${history.length}`}
            alt="Generated World Frame"
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        ) : (
          <p style={{ color: "#8b949e", margin: 0 }}>Upload a starting frame to begin simulation.</p>
        )}
      </div>

      <div>
        <div style={{ fontSize: "0.82rem", color: "#8b949e", marginBottom: "8px" }}>Generated Frame Timeline</div>
        <div style={{ display: "flex", gap: "8px", overflowX: "auto", paddingBottom: "4px" }}>
          {history.map((item, idx) => (
            <div key={`${item.step}-${idx}`} style={{ minWidth: "96px", border: "1px solid #30363d", borderRadius: "8px", padding: "4px", background: "#0d1117" }}>
              <img src={`${item.url}?v=${idx}`} alt={`Step ${item.step}`} style={{ width: "100%", height: "54px", objectFit: "cover", borderRadius: "4px" }} />
              <div style={{ fontSize: "0.7rem", color: "#c9d1d9", marginTop: "4px" }}>#{item.step} {item.action.replace("MOVE_", "").replace("TURN_", "")}</div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}