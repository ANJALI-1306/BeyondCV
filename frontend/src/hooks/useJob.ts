import { useMutation } from '@tanstack/react-query';
import { jobApi } from '@/services/jobApi';

export const useUploadJob = () => {
  return useMutation({
    mutationFn: jobApi.uploadJob,
  });
};
