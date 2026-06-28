import { useMutation } from '@tanstack/react-query';
import { explainabilityApi } from '@/services/explainabilityApi';
import { ExplanationResponse } from '@/types';

export const useExplanation = () => {
  return useMutation({
    mutationFn: ({ candidateId, predictionScore, ranking }: { candidateId: string; predictionScore: number; ranking?: number }) =>
      explainabilityApi.getExplanation(candidateId, predictionScore, ranking),
  });
};
