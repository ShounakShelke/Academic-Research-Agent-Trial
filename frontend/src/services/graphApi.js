import { apiRequest } from './apiClient';

export const graphApi = {
  get: () => apiRequest('/api/graph'),
  stats: () => apiRequest('/api/graph/stats')
};
