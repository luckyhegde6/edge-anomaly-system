import {
  Chart as ChartJS,
  LineElement,
  PointElement,
  LinearScale,
  CategoryScale
} from "chart.js";

import { Line } from "react-chartjs-2";
import { SensorData } from "../types/sensor";

ChartJS.register(LineElement, PointElement, LinearScale, CategoryScale);

interface Props {
  data: SensorData[];
}

export default function SensorChart({ data }: Props) {
  return (
    <div style={{ width: "80%", margin: "auto" }}>
      <Line
        data={{
          labels: data.map((_, i) => i),
          datasets: [
            {
              label: "Sensor Values",
              data: data.map(d => d.value),
              borderColor: "blue",
              tension: 0.3
            }
          ]
        }}
      />
    </div>
  );
}