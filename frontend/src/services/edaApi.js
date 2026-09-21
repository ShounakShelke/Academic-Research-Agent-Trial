import { apiClient } from './apiClient';

export const edaApi = {
  runEDA: (datasetId) => apiClient.post('/api/eda', { dataset_id: datasetId }),
  run: (datasetId) => apiClient.post('/api/eda', { dataset_id: datasetId }),
};
