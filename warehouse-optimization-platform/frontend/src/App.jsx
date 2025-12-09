import { BrowserRouter, Routes, Route } from "react-router-dom";
import WarehouseEditor from "./pages/WarehouseEditor";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/editor" element={<WarehouseEditor />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
