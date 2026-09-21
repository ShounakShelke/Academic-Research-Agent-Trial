import { apiRequest } from './apiClient';

export const evidenceApi = {
  claims: () => apiRequest('/api/claims'),
  verify: (id) => apiRequest(`/api/claims/${id}/verify`, { method: 'POST' })
};
