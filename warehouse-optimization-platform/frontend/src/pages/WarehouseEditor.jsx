import React, { useEffect, useState } from "react";
import WarehouseGrid from "../components/WarehouseGrid";
import Toolbar from "../components/Toolbar";
import axios from "axios";

export default function WarehouseEditor() {
  const [warehouse, setWarehouse] = useState(null);
  const [selectedType, setSelectedType] = useState("shelf");
  const [selectedZone, setSelectedZone] = useState("none");

  useEffect(() => {
    axios.get("http://localhost:8000/warehouse/<PUT-ID-HERE>")
      .then((res) => setWarehouse(res.data));
  }, []);

  const handleCellClick = (cell) => {
    axios.put("http://localhost:8000/warehouse/update-node", {
      warehouseId: warehouse.warehouseId,
      x: cell.x,
      y: cell.y,
      type: selectedType,
      zone: selectedZone,
    })
    .then(() => {
      const updatedLayout = warehouse.layout.map((n) =>
        n.x === cell.x && n.y === cell.y
          ? { ...n, type: selectedType, zone: selectedZone }
          : n
      );
      setWarehouse({ ...warehouse, layout: updatedLayout });
    });
  };

  if (!warehouse) return <p>Loading...</p>;

  return (
    <div style={{ padding: "20px" }}>
      <h1>Warehouse Editor</h1>

      <Toolbar setType={setSelectedType} setZone={setSelectedZone} />

      <WarehouseGrid
        rows={warehouse.rows}
        cols={warehouse.cols}
        layout={warehouse.layout}
        onCellClick={handleCellClick}
      />
    </div>
  );
}
