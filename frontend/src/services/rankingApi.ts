import api from '@/lib/api';
import { RankingRequest, RankingResponse } from '@/types';

export const rankingApi = {
  // Rank specific candidates
  rankCandidates: async (request: RankingRequest) => {
    const response = await api.post('/rank/', request);
    return response.data as RankingResponse;
  },

  // Batch rank all stored candidates
  batchRank: async (jobDescription: string) => {
    const response = await api.post('/rank/batch', jobDescription, {
      headers: { 'Content-Type': 'text/plain' },
    });
    return response.data as RankingResponse;
  },
};
