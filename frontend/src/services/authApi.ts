import api from '@/lib/api'

export interface LoginRequest {
  username: string
  password: string
}

export interface TokenResponse {
  access_token: string
  token_type: string
  username: string
}

export interface UserResponse {
  username: string
  email: string
}

export const authApi = {
  login: async (data: LoginRequest): Promise<TokenResponse> => {
    const response = await api.post<TokenResponse>('/auth/login', data)
    return response.data
  },

  getCurrentUser: async (username: string): Promise<UserResponse> => {
    const response = await api.get<UserResponse>(`/auth/me?username=${username}`)
    return response.data
  },
}
