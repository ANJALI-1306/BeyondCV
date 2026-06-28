import api from '@/lib/api';
import { Candidate, CandidateResponse } from '@/types';

export const candidateApi = {
  // Upload and parse resume
  uploadResume: async (file: File) => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await api.post('/candidate/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return response.data as Candidate;
  },

  // Create candidate from JSON
  createCandidate: async (candidateData: any) => {
    const response = await api.post('/candidate/', candidateData);
    return response.data as Candidate;
  },

  // Get candidate by ID
  getCandidate: async (candidateId: string) => {
    const response = await api.get(`/candidate/${candidateId}`);
    return response.data as CandidateResponse;
  },

  // Get all candidates
  getAllCandidates: async () => {
    const response = await api.get('/candidate/');
    return response.data as CandidateResponse[];
  },
};
