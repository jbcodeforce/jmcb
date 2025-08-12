import { defineStore } from 'pinia'
import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('token'),
    isAuthenticated: !!localStorage.getItem('token')
  }),

  actions: {
    async login(email, password) {
      try {
        const formData = new FormData()
        formData.append('username', email)
        formData.append('password', password)

        const response = await axios.post(`${API_BASE_URL}/token`, formData, {
          headers: {
            'Content-Type': 'application/x-www-form-urlencoded'
          }
        })

        this.token = response.data.access_token
        localStorage.setItem('token', this.token)
        this.isAuthenticated = true

        // Get user data
        await this.fetchUser()

        return { success: true }
      } catch (error) {
        return {
          success: false,
          message: error.response?.data?.detail || 'Login failed'
        }
      }
    },

    async register(email, username, password) {
      try {
        const response = await axios.post(`${API_BASE_URL}/register`, {
          email,
          username,
          password
        })

        return { success: true, user: response.data }
      } catch (error) {
        return {
          success: false,
          message: error.response?.data?.detail || 'Registration failed'
        }
      }
    },

    async fetchUser() {
      try {
        const response = await axios.get(`${API_BASE_URL}/users/me`, {
          headers: {
            Authorization: `Bearer ${this.token}`
          }
        })
        this.user = response.data
      } catch (error) {
        this.logout()
      }
    },

    logout() {
      this.user = null
      this.token = null
      this.isAuthenticated = false
      localStorage.removeItem('token')
    },

    async initializeAuth() {
      if (this.token) {
        await this.fetchUser()
      }
    }
  }
})