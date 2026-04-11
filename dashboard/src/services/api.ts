import axios from "axios";
import { SensorData } from "../types/sensor";

const API = axios.create({
  baseURL: "http://192.168.0.9:5000"
});

export const fetchData = async (): Promise<SensorData[]> => {
  const res = await API.get<SensorData[]>("/data");
  return res.data;
};