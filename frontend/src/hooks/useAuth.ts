import { useMutation } from '@tanstack/react-query'
import { authApi, LoginRequest, TokenResponse } from '@/services/authApi'

export const useLogin = () => {
  return useMutation({
    mutationFn: (data: LoginRequest) => authApi.login(data),
  })
}
