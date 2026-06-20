import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000",
  timeout: 20000,
});

let tokenPromise;

async function getDemoToken() {
  if (!tokenPromise) {
    tokenPromise = api.get("/auth/demo-token").then(({ data }) => data.access_token);
  }
  return tokenPromise;
}

api.interceptors.request.use(async (config) => {
  if (!config.url?.startsWith("/auth")) {
    const token = await getDemoToken();
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const analyzeReport = (payload) => api.post("/analyze", payload);
export const analyzeReportAsync = (payload) => api.post("/analyze/async", payload);
export const getReports = () => api.get("/reports");
export const getHealth = () => api.get("/health");
export const login = (payload) => api.post("/auth/login", payload);
export const alertsWebSocketUrl = () => {
  const base = import.meta.env.VITE_API_URL || "http://localhost:8000";
  return base.replace(/^http/, "ws") + "/ws/alerts";
};

export default api;
