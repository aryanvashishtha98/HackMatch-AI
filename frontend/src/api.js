import axios from "axios";

const api = axios.create({
  baseURL: "https://hackmatch-ai-8cfr.onrender.com/api",
});

export default api;