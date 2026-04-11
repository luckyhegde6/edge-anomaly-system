import { SensorData } from "../types/sensor";

interface Props {
  data: SensorData[];
}

export default function AnomalyAlert({ data }: Props) {
  const anomalies = data.filter(d => d.anomaly);

  return (
    <div style={{ padding: "20px" }}>
      <h3>⚠️ Anomalies</h3>

      {anomalies.length === 0 && <p>No anomalies detected</p>}

      {anomalies.map((a, i) => (
        <div key={i} style={{ color: "red" }}>
          Value: {a.value}
        </div>
      ))}
    </div>
  );
}