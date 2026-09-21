import { apiRequest } from './apiClient';

export const chatApi = {
  send: ({ message, model, provider, sessionId }) => apiRequest('/api/chat', {
    method: 'POST',
    body: JSON.stringify({ message, model, provider, session_id: sessionId })
  })
};
