import { apiRequest } from './apiClient';

export const reproducibilityApi = {
  get: (experimentId) => apiRequest(`/api/reproducibility/${experimentId}`),
  check: (experimentId) => apiRequest(`/api/reproducibility/${experimentId}/check`, { method: 'POST' })
};
