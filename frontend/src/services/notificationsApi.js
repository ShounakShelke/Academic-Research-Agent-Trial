import { apiClient } from './apiClient';

export const notificationsApi = {
  getNotifications: () => apiClient.get('/api/notifications'),
  list: () => apiClient.get('/api/notifications'),
  markRead: (id) => apiClient.post(`/api/notifications/${id}/read`),
};
