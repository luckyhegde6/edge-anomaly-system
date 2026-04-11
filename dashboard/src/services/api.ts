import axios from "axios";
import { SensorData } from "../types/sensor";

const API = axios.create({
  baseURL: "/api"
});

export const fetchData = async (): Promise<SensorData[]> => {
  const res = await API.get<SensorData[]>("/data");
  return res.data;
};