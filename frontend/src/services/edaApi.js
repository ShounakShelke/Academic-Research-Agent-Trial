import { apiRequest } from './apiClient';

export const edaApi = {
  run: (datasetId) => apiRequest('/api/eda', { method: 'POST', body: JSON.stringify({ datasetId }) })
};
