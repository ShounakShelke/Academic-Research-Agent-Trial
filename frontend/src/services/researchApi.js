import { apiRequest } from './apiClient';

export const researchApi = {
  list: () => apiRequest('/api/research'),
  stats: () => apiRequest('/api/research/stats'),
  get: (id) => apiRequest(`/api/research/${id}`)
};
