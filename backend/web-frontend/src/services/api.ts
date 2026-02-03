import axios from 'axios';
import { AuthResponse, LoginCredentials, Dataset } from '../types';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      const refreshToken = localStorage.getItem('refresh_token');
      if (refreshToken) {
        try {
          const response = await axios.post(`${API_BASE_URL}/auth/token/refresh/`, {
            refresh: refreshToken,
          });
          const { access } = response.data;
          localStorage.setItem('access_token', access);
          
          error.config.headers.Authorization = `Bearer ${access}`;
          return api.request(error.config);
        } catch (refreshError) {
          localStorage.removeItem('access_token');
          localStorage.removeItem('refresh_token');
          window.location.href = '/login';
        }
      } else {
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

export const authService = {
  login: async (credentials: LoginCredentials): Promise<AuthResponse> => {
    const response = await api.post('/auth/login/', credentials);
    return response.data;
  },
  
  logout: () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
  },
  
  isAuthenticated: (): boolean => {
    return !!localStorage.getItem('access_token');
  },
};

export const datasetService = {
  uploadCSV: async (file: File): Promise<Dataset> => {
    const formData = new FormData();
    formData.append('csv_file', file);
    
    const response = await api.post('/upload-csv/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },
  
  getLatestSummary: async (): Promise<Dataset> => {
    const response = await api.get('/summary/latest/');
    return response.data;
  },
  
  getHistory: async (): Promise<Dataset[]> => {
    const response = await api.get('/summary/history/');
    return response.data;
  },
  
  getDataset: async (id: number): Promise<Dataset> => {
    const response = await api.get(`/dataset/${id}/`);
    return response.data;
  },
  
  downloadPDF: async (id: number): Promise<Blob> => {
    const response = await api.get(`/report/${id}/pdf/`, {
      responseType: 'blob',
    });
    return response.data;
  },
};

export default api;