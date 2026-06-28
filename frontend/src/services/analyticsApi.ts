import api from '@/lib/api';
import { Analytics } from '@/types';

export const analyticsApi = {
  // Get analytics data
  getAnalytics: async () => {
    const response = await api.get('/analytics/');
    return response.data;
  },
};
