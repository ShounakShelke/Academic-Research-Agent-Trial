import { apiRequest } from './apiClient';

export const literatureApi = {
  list: () => apiRequest('/api/papers'),
  search: (query) => apiRequest(`/api/literature/search?q=${encodeURIComponent(query)}`),
  get: (id) => apiRequest(`/api/papers/${id}`)
};
