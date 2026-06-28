import { useQuery } from '@tanstack/react-query';
import { analyticsApi } from '@/services/analyticsApi';
import { Analytics } from '@/types';

export const useAnalytics = () => {
  return useQuery({
    queryKey: ['analytics'],
    queryFn: analyticsApi.getAnalytics,
    refetchInterval: 60000, // Refetch every minute
  });
};
