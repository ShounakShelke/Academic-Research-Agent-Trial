import { apiRequest } from './apiClient';

export const datasetApi = {
  list: () => apiRequest('/api/datasets'),
  get: (id) => apiRequest(`/api/datasets/${id}`),
  statistics: (id) => apiRequest(`/api/datasets/${id}/statistics`)
};
