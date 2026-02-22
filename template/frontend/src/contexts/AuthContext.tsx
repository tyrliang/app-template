import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
} from "react"
import type { ReactNode } from "react"
import apiClient from "@/lib/apiClient"

interface User {
  id: string
  email: string
  full_name: string
  role: string
  is_active: boolean
}

interface AuthContextValue {
  user: User | null
  isAdmin: boolean
  login: (token: string) => void
  logout: () => void
  isLoading: boolean
}

const AuthContext = createContext<AuthContextValue | null>(null)

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  const fetchUser = useCallback(async () => {
    const token = localStorage.getItem("token")
    if (!token) {
      setIsLoading(false)
      return
    }
    try {
      const { data } = await apiClient.get<User>("/auth/me")
      setUser(data)
    } catch {
      localStorage.removeItem("token")
      setUser(null)
    } finally {
      setIsLoading(false)
    }
  }, [])

  useEffect(() => {
    fetchUser()
  }, [fetchUser])

  const login = useCallback((token: string) => {
    localStorage.setItem("token", token)
    // Decode JWT payload to set user immediately
    try {
      const payload = JSON.parse(atob(token.split(".")[1]))
      // We'll still fetch the full user from the API
      apiClient.get<User>("/auth/me").then(({ data }) => setUser(data))
      void payload // used for immediate feedback if needed
    } catch {
      fetchUser()
    }
  }, [fetchUser])

  const logout = useCallback(() => {
    localStorage.removeItem("token")
    setUser(null)
    window.location.href = "/login"
  }, [])

  const value = useMemo(
    () => ({
      user,
      isAdmin: user?.role === "admin",
      login,
      logout,
      isLoading,
    }),
    [user, login, logout, isLoading]
  )

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export function useAuth() {
  const ctx = useContext(AuthContext)
  if (!ctx) throw new Error("useAuth must be used within AuthProvider")
  return ctx
}
