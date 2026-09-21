import { apiClient } from './apiClient';

export const evidenceApi = {
  getClaims: (params) => apiClient.get('/api/claims', params),
  claims: (params) => apiClient.get('/api/claims', params),
  getClaimById: (id) => apiClient.get(`/api/claims/${id}`),
  getEvidence: (claimId) => apiClient.get(`/api/claims/${claimId}/evidence`),
  verifyClaim: (claimId) => apiClient.post(`/api/claims/${claimId}/verify`),
  verify: (claimId) => apiClient.post(`/api/claims/${claimId}/verify`),
};
