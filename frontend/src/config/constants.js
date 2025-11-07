/**
 * Application constants
 */

export const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export const COFFEE_TYPES = {
  ESPRESSO: 'espresso',
  DOUBLE_ESPRESSO: 'double-espresso',
  AMERICANO: 'americano'
}

export const MESSAGE_TYPES = {
  SUCCESS: 'success',
  ERROR: 'error',
  INFO: 'info',
  WARNING: 'warning'
}

export const MAX_MESSAGES = 10

export const DEFAULT_STATUS = {
  water_level_ml: 2000,
  coffee_level_g: 500,
  water_capacity_ml: 2000,
  coffee_capacity_g: 500,
  message: ''
}

