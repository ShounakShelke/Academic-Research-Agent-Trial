import { apiClient } from './apiClient';

export const reportApi = {
  generateReport: (projectId, format = 'markdown') =>
    apiClient.post('/api/report', { project_id: projectId, format }),
  generate: (projectId, format = 'markdown') =>
    apiClient.post('/api/report', { project_id: projectId, format }),
};
