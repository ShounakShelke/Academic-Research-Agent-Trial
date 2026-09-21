import { apiClient } from './apiClient';

export const agentApi = {
  getRuns: (params) => apiClient.get('/api/agents/runs', params),
  runs: (params) => apiClient.get('/api/agents/runs', params),
  getRunById: (id) => apiClient.get(`/api/agents/runs/${id}`),
  runAgent: (agentName, task, projectId, inputPayload) => 
    apiClient.post('/api/agents/run', {
      agent_name: agentName,
      task,
      project_id: projectId,
      input_payload: inputPayload || {}
    }),
};
