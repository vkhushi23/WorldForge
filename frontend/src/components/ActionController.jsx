const CONTROLS = [
  { label: "W — Forward", action: "MOVE_FORWARD" },
  { label: "A — Left", action: "TURN_LEFT" },
  { label: "S — Backward", action: "MOVE_BACKWARD" },
  { label: "D — Right", action: "TURN_RIGHT" },
];

export default function ActionController({ onAction, disabled, lastAction }) {
  return (
    <section style={{ background: "rgba(22, 27, 34, 0.85)", border: "1px solid #30363d", borderRadius: "14px", padding: "16px" }}>
      <h2 style={{ margin: "0 0 8px", fontSize: "1rem" }}>2. Action Controller</h2>
      <p style={{ margin: "0 0 12px", fontSize: "0.84rem", color: "#8b949e" }}>
        Use <strong>W / A / S / D</strong> keys or click below. Last: <strong>{lastAction}</strong>
      </p>
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "8px" }}>
        {CONTROLS.map((btn) => (
          <button
            key={btn.action}
            type="button"
            disabled={disabled}
            onClick={() => onAction(btn.action)}
            style={{
              padding: "10px",
              borderRadius: "8px",
              border: "1px solid #30363d",
              background: disabled ? "#161b22" : "#21262d",
              color: disabled ? "#6e7681" : "#f0f6fc",
              cursor: disabled ? "not-allowed" : "pointer",
              fontWeight: 600,
              fontSize: "0.85rem",
            }}
          >
            {btn.label}
          </button>
        ))}
      </div>
    </section>
  );
}