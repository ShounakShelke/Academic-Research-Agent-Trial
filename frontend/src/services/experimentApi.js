import { apiClient } from './apiClient';

export const experimentApi = {
  getExperiments: (params) => apiClient.get('/api/experiments', params),
  list: (params) => apiClient.get('/api/experiments', params),
  getExperimentById: (id) => apiClient.get(`/api/experiments/${id}`),
  createExperiment: (data) => apiClient.post('/api/experiments', data),
  create: (data) => apiClient.post('/api/experiments', data),
  runExperiment: (id) => apiClient.post(`/api/experiments/${id}/run`),
  run: (id) => apiClient.post(`/api/experiments/${id}/run`),
};
