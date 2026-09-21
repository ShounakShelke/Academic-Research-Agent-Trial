import { apiClient } from './apiClient';

export const datasetApi = {
  getDatasets: (params) => apiClient.get('/api/datasets', params),
  list: (params) => apiClient.get('/api/datasets', params),
  getDatasetById: (id) => apiClient.get(`/api/datasets/${id}`),
  getSchema: (id) => apiClient.get(`/api/datasets/${id}/schema`),
  getPreview: (id) => apiClient.get(`/api/datasets/${id}/preview`),
  getStatistics: (id) => apiClient.get(`/api/datasets/${id}/statistics`),
  registerDataset: (data) => apiClient.post('/api/datasets', data),
  register: (data) => apiClient.post('/api/datasets', data),
};
