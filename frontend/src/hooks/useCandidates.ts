import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { candidateApi } from '@/services/candidateApi';
import { Candidate, CandidateResponse } from '@/types';

export const useCandidates = () => {
  return useQuery({
    queryKey: ['candidates'],
    queryFn: candidateApi.getAllCandidates,
  });
};

export const useCandidate = (candidateId: string) => {
  return useQuery({
    queryKey: ['candidate', candidateId],
    queryFn: () => candidateApi.getCandidate(candidateId),
    enabled: !!candidateId,
  });
};

export const useUploadResume = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: candidateApi.uploadResume,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['candidates'] });
    },
  });
};

export const useCreateCandidate = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: candidateApi.createCandidate,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['candidates'] });
    },
  });
};
