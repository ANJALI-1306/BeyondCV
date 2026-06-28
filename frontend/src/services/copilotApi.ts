import api from '@/lib/api';
import { CopilotRequest, CopilotResponse } from '@/types';

export const copilotApi = {
  // Ask copilot a question
  askQuestion: async (request: CopilotRequest) => {
    const response = await api.post('/copilot/', request);
    return response.data as CopilotResponse;
  },
};
