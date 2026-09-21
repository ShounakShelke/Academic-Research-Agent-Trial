import { apiRequest } from './apiClient';

export const notificationsApi = {
  list: () => apiRequest('/api/notifications'),
  markRead: (id) => apiRequest(`/api/notifications/${id}/read`, { method: 'POST' })
};
