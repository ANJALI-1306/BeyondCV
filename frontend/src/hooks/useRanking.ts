import { useMutation, useQueryClient } from '@tanstack/react-query';
import { rankingApi } from '@/services/rankingApi';
import { RankingRequest } from '@/types';

export const useRankCandidates = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (request: RankingRequest) =>
      rankingApi.rankCandidates(request),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['rankings'] });
    },
  });
};

export const useBatchRank = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (jobDescription: string) =>
      rankingApi.batchRank(jobDescription),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['rankings'] });
    },
  });
};
