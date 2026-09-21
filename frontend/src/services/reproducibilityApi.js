import { apiClient } from './apiClient';

export const reproducibilityApi = {
  getRecord: (experimentId) => apiClient.get(`/api/reproducibility/${experimentId}`),
  checkReproducibility: (experimentId) => apiClient.post(`/api/reproducibility/${experimentId}/check`),
};
