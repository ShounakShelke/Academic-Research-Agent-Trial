import { apiRequest } from './apiClient';

export const experimentApi = {
  list: () => apiRequest('/api/experiments'),
  run: (id, seed = 42) => apiRequest(`/api/experiments/${id}/run`, { method: 'POST', body: JSON.stringify({ seed }) })
};
