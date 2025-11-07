/**
 * Composable for coffee machine functionality
 */
import { ref, reactive } from 'vue'
import apiService from '../services/api'
import { DEFAULT_STATUS, MESSAGE_TYPES, MAX_MESSAGES } from '../config/constants'

export function useCoffeeMachine() {
  const loading = ref(false)
  const status = reactive({ ...DEFAULT_STATUS })
  const messages = ref([])

  // Add a message to the messages array
  const addMessage = (text, type = MESSAGE_TYPES.INFO) => {
    messages.value.unshift({
      text,
      type,
      timestamp: new Date()
    })
    // Keep only last N messages
    if (messages.value.length > MAX_MESSAGES) {
      messages.value = messages.value.slice(0, MAX_MESSAGES)
    }
  }

  // Clear all messages
  const clearMessages = () => {
    messages.value = []
  }

  // Refresh machine status
  const refreshStatus = async () => {
    loading.value = true
    try {
      const data = await apiService.getStatus()
      Object.assign(status, data)
      addMessage('Status refreshed successfully', MESSAGE_TYPES.SUCCESS)
    } catch (error) {
      addMessage(`Error: ${error.message}`, MESSAGE_TYPES.ERROR)
    } finally {
      loading.value = false
    }
  }

  // Make coffee
  const makeCoffee = async (type) => {
    loading.value = true
    try {
      let data
      switch (type) {
        case 'espresso':
          data = await apiService.makeEspresso()
          break
        case 'double-espresso':
          data = await apiService.makeDoubleEspresso()
          break
        case 'americano':
          data = await apiService.makeAmericano()
          break
        default:
          throw new Error(`Unknown coffee type: ${type}`)
      }
      
      addMessage(data.message, MESSAGE_TYPES.SUCCESS)
      // Update status
      status.water_level_ml = data.water_remaining_ml
      status.coffee_level_g = data.coffee_remaining_g
    } catch (error) {
      addMessage(`Error: ${error.message}`, MESSAGE_TYPES.ERROR)
    } finally {
      loading.value = false
    }
  }

  // Fill container
  const fillContainer = async (type, amount) => {
    if (!amount || amount <= 0) {
      addMessage('Please enter a valid amount', MESSAGE_TYPES.ERROR)
      return
    }

    loading.value = true
    try {
      let data
      if (type === 'water') {
        data = await apiService.fillWater(amount)
      } else if (type === 'coffee') {
        data = await apiService.fillCoffee(amount)
      } else {
        throw new Error(`Unknown container type: ${type}`)
      }
      
      addMessage(data.message, MESSAGE_TYPES.SUCCESS)
      // Update status
      Object.assign(status, data)
    } catch (error) {
      addMessage(`Error: ${error.message}`, MESSAGE_TYPES.ERROR)
    } finally {
      loading.value = false
    }
  }

  return {
    loading,
    status,
    messages,
    addMessage,
    clearMessages,
    refreshStatus,
    makeCoffee,
    fillContainer
  }
}

