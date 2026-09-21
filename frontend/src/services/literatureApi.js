import { apiClient } from './apiClient';

export const literatureApi = {
  getPapers: (params) => apiClient.get('/api/papers', params),
  list: (params) => apiClient.get('/api/papers', params),
  getPaperById: (id) => apiClient.get(`/api/papers/${id}`),
  search: (query) => apiClient.get('/api/literature/search', { q: query }),
  createPaper: (data) => apiClient.post('/api/papers', data),
  create: (data) => apiClient.post('/api/papers', data),
  extractPaper: (id) => apiClient.post(`/api/papers/${id}/extract`),
  extract: (id) => apiClient.post(`/api/papers/${id}/extract`),
};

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

export const edaApi = {
  runEDA: (datasetId) => apiClient.post('/api/eda', { dataset_id: datasetId }),
  run: (datasetId) => apiClient.post('/api/eda', { dataset_id: datasetId }),
};

export const experimentApi = {
  getExperiments: (params) => apiClient.get('/api/experiments', params),
  list: (params) => apiClient.get('/api/experiments', params),
  getExperimentById: (id) => apiClient.get(`/api/experiments/${id}`),
  createExperiment: (data) => apiClient.post('/api/experiments', data),
  create: (data) => apiClient.post('/api/experiments', data),
  runExperiment: (id) => apiClient.post(`/api/experiments/${id}/run`),
  run: (id) => apiClient.post(`/api/experiments/${id}/run`),
};
