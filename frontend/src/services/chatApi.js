import { apiClient } from './apiClient';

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
