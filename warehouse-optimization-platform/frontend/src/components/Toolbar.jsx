import React from "react";

export default function Toolbar({ setType, setZone }) {
  return (
    <div style={{ marginBottom: "15px" }}>
      <h3>Tools</h3>

      <label>Cell Type: </label>
      <select onChange={(e) => setType(e.target.value)}>
        <option value="shelf">Shelf</option>
        <option value="path">Path</option>
        <option value="obstacle">Obstacle</option>
        <option value="empty">Empty</option>
      </select>

      <br /><br />

      <label>Zone: </label>
      <select onChange={(e) => setZone(e.target.value)}>
        <option value="none">None</option>
        <option value="fast">Fast</option>
        <option value="medium">Medium</option>
        <option value="slow">Slow</option>
      </select>
    </div>
  );
}
