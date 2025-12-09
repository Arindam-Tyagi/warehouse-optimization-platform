import React from "react";

export default function WarehouseGrid({ rows, cols, layout, onCellClick }) {
  return (
    <div
      style={{
        display: "grid",
        gridTemplateColumns: `repeat(${cols}, 25px)`,
        gridTemplateRows: `repeat(${rows}, 25px)`,
        gap: "1px"
      }}
    >
      {layout.map((cell, index) => (
        <div
          key={index}
          onClick={() => onCellClick(cell)}
          style={{
            width: 25,
            height: 25,
            cursor: "pointer",
            backgroundColor:
              cell.type === "shelf"
                ? "#4a90e2"       // blue
                : cell.type === "obstacle"
                ? "#000000"       // black
                : cell.zone === "fast"
                ? "#ff4d4d"       // red
                : cell.zone === "medium"
                ? "#ffae42"       // orange
                : cell.zone === "slow"
                ? "#ffff66"       // yellow
                : "#ffffff",      // empty
            border: "1px solid #999"
          }}
        />
      ))}
    </div>
  );
}
