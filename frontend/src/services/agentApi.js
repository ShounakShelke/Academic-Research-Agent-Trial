import { apiRequest } from './apiClient';

export const agentApi = {
  runs: () => apiRequest('/api/agents/runs')
};
