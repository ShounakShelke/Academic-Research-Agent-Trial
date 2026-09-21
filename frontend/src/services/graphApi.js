import { apiClient } from './apiClient';

export const graphApi = {
  getGraph: (limit = 150) => apiClient.get('/api/graph', { limit }),
  get: (limit = 150) => apiClient.get('/api/graph', { limit }),
  getStats: () => apiClient.get('/api/graph/stats'),
  stats: () => apiClient.get('/api/graph/stats'),
  getNode: (id) => apiClient.get(`/api/graph/node/${id}`),
  getNeighbors: (id) => apiClient.get(`/api/graph/node/${id}/neighbors`),
  search: (q) => apiClient.get('/api/graph/search', { q }),
  findPath: (fromId, toId) => apiClient.get('/api/graph/path', { from: fromId, to: toId }),
  sync: () => apiClient.post('/api/graph/sync'),
};

export const evidenceApi = {
  getClaims: (params) => apiClient.get('/api/claims', params),
  claims: (params) => apiClient.get('/api/claims', params),
  getClaimById: (id) => apiClient.get(`/api/claims/${id}`),
  getEvidence: (claimId) => apiClient.get(`/api/claims/${claimId}/evidence`),
  verifyClaim: (claimId) => apiClient.post(`/api/claims/${claimId}/verify`),
  verify: (claimId) => apiClient.post(`/api/claims/${claimId}/verify`),
};

export const reproducibilityApi = {
  getRecord: (experimentId) => apiClient.get(`/api/reproducibility/${experimentId}`),
  checkReproducibility: (experimentId) => apiClient.post(`/api/reproducibility/${experimentId}/check`),
};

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

export const chatApi = {
  sendMessage: (message, sessionId, projectId, model, provider) =>
    apiClient.post('/api/chat', {
      message,
      session_id: sessionId,
      project_id: projectId,
      model,
      provider
    }),
  send: (payload) => apiClient.post('/api/chat', payload),
  getSessions: () => apiClient.get('/api/chat/sessions'),
  getSessionMessages: (sessionId) => apiClient.get(`/api/chat/sessions/${sessionId}/messages`),
};

export const notificationsApi = {
  getNotifications: () => apiClient.get('/api/notifications'),
  list: () => apiClient.get('/api/notifications'),
  markRead: (id) => apiClient.post(`/api/notifications/${id}/read`),
};

export const reportApi = {
  generateReport: (projectId, format = 'markdown') =>
    apiClient.post('/api/report', { project_id: projectId, format }),
  generate: (projectId, format = 'markdown') =>
    apiClient.post('/api/report', { project_id: projectId, format }),
};
