import { apiRequest } from './apiClient';

export const reportApi = {
  get: (projectId = 'proj-001') => apiRequest(`/api/report?project_id=${encodeURIComponent(projectId)}`)
};
