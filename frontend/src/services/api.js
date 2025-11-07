/**
 * API service layer for making HTTP requests
 */
import axios from 'axios'
import { API_BASE_URL } from '../config/constants'

// Create axios instance with default config
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Request interceptor
apiClient.interceptors.request.use(
  (config) => {
    // Add any auth tokens or headers here if needed
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor
apiClient.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    // Handle common errors
    if (error.response) {
      // Server responded with error status
      const message = error.response.data?.detail || error.response.data?.message || 'An error occurred'
      return Promise.reject(new Error(message))
    } else if (error.request) {
      // Request made but no response
      return Promise.reject(new Error('Network error: Could not reach the server'))
    } else {
      // Something else happened
      return Promise.reject(error)
    }
  }
)

// API service methods
export const apiService = {
  // Get machine status
  async getStatus() {
    const response = await apiClient.get('/api/status')
    return response.data
  },

  // Make espresso
  async makeEspresso() {
    const response = await apiClient.post('/api/make/espresso')
    return response.data
  },

  // Make double espresso
  async makeDoubleEspresso() {
    const response = await apiClient.post('/api/make/double-espresso')
    return response.data
  },

  // Make americano
  async makeAmericano() {
    const response = await apiClient.post('/api/make/americano')
    return response.data
  },

  // Fill water container
  // @param {number} amount - Amount in milliliters
  async fillWater(amount) {
    const response = await apiClient.post('/api/fill/water', { amount })
    return response.data
  },

  // Fill coffee container
  // @param {number} amount - Amount in grams
  async fillCoffee(amount) {
    const response = await apiClient.post('/api/fill/coffee', { amount })
    return response.data
  }
}

export default apiService

