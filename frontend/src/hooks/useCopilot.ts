import { useMutation } from '@tanstack/react-query';
import { copilotApi } from '@/services/copilotApi';
import { CopilotRequest, CopilotResponse } from '@/types';

export const useCopilot = () => {
  return useMutation({
    mutationFn: (request: CopilotRequest) => copilotApi.askQuestion(request),
  });
};
