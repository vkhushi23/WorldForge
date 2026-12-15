export default function ImageUpload({ onUpload, disabled }) {
  const onFileChange = (e) => {
    const file = e.target.files?.[0];
    if (file) onUpload(file);
  };

  return (
    <section style={{ background: "rgba(22, 27, 34, 0.85)", border: "1px solid #30363d", borderRadius: "14px", padding: "16px" }}>
      <h2 style={{ margin: "0 0 8px", fontSize: "1rem" }}>1. Upload Starting Scene</h2>
      <p style={{ margin: "0 0 12px", fontSize: "0.84rem", color: "#8b949e" }}>
        Upload a warehouse, room, or street scene to initialize the world state.
      </p>
      <label
        style={{
          display: "block",
          padding: "12px",
          textAlign: "center",
          border: "1px dashed #484f58",
          borderRadius: "10px",
          cursor: disabled ? "not-allowed" : "pointer",
          fontSize: "0.88rem",
          color: "#79c0ff",
        }}
      >
        Choose Image (PNG / JPG / WEBP)
        <input type="file" accept="image/*" onChange={onFileChange} disabled={disabled} style={{ display: "none" }} />
      </label>
    </section>
  );
}