import { useEffect, useState } from "react";
import { fetchData } from "./services/api";
import SensorChart from "./components/SensorChart";
import AnomalyAlert from "./components/AnomalyAlert";
import { SensorData } from "./types/sensor";

function App() {
  const [data, setData] = useState<SensorData[]>([]);

  useEffect(() => {
    const interval = setInterval(async () => {
      try {
        const res = await fetchData();
        setData(res);
      } catch (err) {
        console.error("API error", err);
      }
    }, 2000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div>
      <h1 style={{ textAlign: "center" }}>
        🚀 Edge AI Dashboard
      </h1>

      <SensorChart data={data} />
      <AnomalyAlert data={data} />
    </div>
  );
}

export default App;