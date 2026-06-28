import api from '@/lib/api';
import { ExplanationResponse } from '@/types';

export const explainabilityApi = {
  // Get explanation for a candidate
  getExplanation: async (
    candidateId: string,
    predictionScore: number,
    ranking?: number
  ) => {
    const response = await api.get(`/explain/candidate/${candidateId}`, {
      params: {
        prediction_score: predictionScore,
        ranking: ranking,
      },
    });
    return response.data as ExplanationResponse;
  },
};
