import { apiClient } from './apiClient';

export const researchApi = {
  getProjects: (params) => apiClient.get('/api/research', params),
  list: (params) => apiClient.get('/api/research', params),
  getProjectById: (id) => apiClient.get(`/api/research/${id}`),
  getStats: () => apiClient.get('/api/research/stats'),
  stats: () => apiClient.get('/api/research/stats'),
  createProject: (data) => apiClient.post('/api/research', data),
  create: (data) => apiClient.post('/api/research', data),
  updateProject: (id, data) => apiClient.patch(`/api/research/${id}`, data),
  detectGaps: (id) => apiClient.post(`/api/research/${id}/gap`),
  generateHypothesis: (id) => apiClient.post(`/api/research/${id}/hypothesis`),
};
