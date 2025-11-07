<template>
  <div class="coffee-machine">
    <div class="machine-container">
      <h1 class="title">☕ Coffee Machine</h1>
      
      <!-- Status Display -->
      <div class="status-section">
        <h2>Machine Status</h2>
        <div class="status-grid">
          <div class="status-item">
            <div class="status-label">Water</div>
            <div class="status-value">{{ status.water_level_ml.toFixed(1) }} ml</div>
            <div class="status-bar">
              <div 
                class="status-bar-fill water" 
                :style="{ width: (status.water_level_ml / status.water_capacity_ml * 100) + '%' }"
              ></div>
            </div>
            <div class="status-capacity">Capacity: {{ status.water_capacity_ml.toFixed(1) }} ml</div>
          </div>
          <div class="status-item">
            <div class="status-label">Coffee</div>
            <div class="status-value">{{ status.coffee_level_g.toFixed(1) }} g</div>
            <div class="status-bar">
              <div 
                class="status-bar-fill coffee" 
                :style="{ width: (status.coffee_level_g / status.coffee_capacity_g * 100) + '%' }"
              ></div>
            </div>
            <div class="status-capacity">Capacity: {{ status.coffee_capacity_g.toFixed(1) }} g</div>
          </div>
        </div>
        <button @click="refreshStatus" class="btn btn-secondary" :disabled="loading">
          {{ loading ? 'Loading...' : 'Refresh Status' }}
        </button>
      </div>

      <!-- Coffee Buttons -->
      <div class="coffee-section">
        <h2>Make Coffee</h2>
        <div class="coffee-buttons">
          <button 
            @click="makeCoffee('espresso')" 
            class="btn btn-coffee espresso"
            :disabled="loading"
          >
            ☕ Espresso
          </button>
          <button 
            @click="makeCoffee('double-espresso')" 
            class="btn btn-coffee double-espresso"
            :disabled="loading"
          >
            ☕☕ Double Espresso
          </button>
          <button 
            @click="makeCoffee('americano')" 
            class="btn btn-coffee americano"
            :disabled="loading"
          >
            ☕ Americano
          </button>
        </div>
      </div>

      <!-- Fill Containers -->
      <div class="fill-section">
        <h2>Fill Containers</h2>
        <div class="fill-inputs">
          <div class="fill-item">
            <label for="water-amount">Water (ml):</label>
            <input 
              id="water-amount"
              type="number" 
              v-model.number="fillAmounts.water" 
              min="0"
              step="0.1"
              class="input"
              placeholder="Enter amount in ml"
            />
            <button 
              @click="fillContainer('water')" 
              class="btn btn-fill"
              :disabled="loading || !fillAmounts.water || fillAmounts.water <= 0"
            >
              Fill Water
            </button>
          </div>
          <div class="fill-item">
            <label for="coffee-amount">Coffee (g):</label>
            <input 
              id="coffee-amount"
              type="number" 
              v-model.number="fillAmounts.coffee" 
              min="0"
              step="0.1"
              class="input"
              placeholder="Enter amount in g"
            />
            <button 
              @click="fillContainer('coffee')" 
              class="btn btn-fill"
              :disabled="loading || !fillAmounts.coffee || fillAmounts.coffee <= 0"
            >
              Fill Coffee
            </button>
          </div>
        </div>
      </div>

      <!-- Messages -->
      <div class="messages-section" v-if="messages.length > 0">
        <h2>Messages</h2>
        <div class="messages">
          <div 
            v-for="(message, index) in messages" 
            :key="index"
            :class="['message', message.type]"
          >
            {{ message.text }}
          </div>
        </div>
        <button @click="clearMessages" class="btn btn-clear">Clear Messages</button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useCoffeeMachine } from './composables/useCoffeeMachine'

export default {
  name: 'App',
  setup() {
    const fillAmounts = ref({
      water: null,
      coffee: null
    })

    const {
      loading,
      status,
      messages,
      addMessage,
      clearMessages,
      refreshStatus,
      makeCoffee,
      fillContainer: fillContainerBase
    } = useCoffeeMachine()

    // Wrapper for fillContainer to handle input clearing
    const fillContainer = async (type) => {
      const amount = type === 'water' ? fillAmounts.value.water : fillAmounts.value.coffee
      await fillContainerBase(type, amount)
      // Clear input after successful fill
      if (type === 'water') {
        fillAmounts.value.water = null
      } else {
        fillAmounts.value.coffee = null
      }
    }

    // Load status on mount
    onMounted(() => {
      refreshStatus()
    })

    return {
      loading,
      status,
      messages,
      fillAmounts,
      refreshStatus,
      makeCoffee,
      fillContainer,
      clearMessages
    }
  }
}
</script>

<style scoped>
.coffee-machine {
  width: 100%;
}

.machine-container {
  background: white;
  border-radius: 20px;
  padding: 40px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
}

.title {
  text-align: center;
  color: #333;
  margin-bottom: 30px;
  font-size: 2.5em;
  font-weight: 700;
}

h2 {
  color: #555;
  margin-bottom: 20px;
  font-size: 1.5em;
  border-bottom: 2px solid #eee;
  padding-bottom: 10px;
}

.status-section,
.coffee-section,
.fill-section,
.messages-section {
  margin-bottom: 30px;
}

.status-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 20px;
}

.status-item {
  background: #f8f9fa;
  padding: 20px;
  border-radius: 10px;
  border: 2px solid #e9ecef;
}

.status-label {
  font-weight: 600;
  color: #666;
  margin-bottom: 10px;
  font-size: 1.1em;
}

.status-value {
  font-size: 1.8em;
  font-weight: 700;
  color: #333;
  margin-bottom: 15px;
}

.status-bar {
  width: 100%;
  height: 25px;
  background: #e9ecef;
  border-radius: 12px;
  overflow: hidden;
  margin-bottom: 10px;
}

.status-bar-fill {
  height: 100%;
  border-radius: 12px;
  transition: width 0.3s ease;
}

.status-bar-fill.water {
  background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
}

.status-bar-fill.coffee {
  background: linear-gradient(90deg, #8b4513 0%, #d2691e 100%);
}

.status-capacity {
  font-size: 0.9em;
  color: #888;
}

.coffee-buttons {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 15px;
}

.btn {
  padding: 15px 25px;
  border: none;
  border-radius: 10px;
  font-size: 1.1em;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-coffee {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}

.btn-coffee:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
}

.btn-coffee:active:not(:disabled) {
  transform: translateY(0);
}

.btn-secondary {
  background: #6c757d;
  color: white;
  width: 100%;
}

.btn-secondary:hover:not(:disabled) {
  background: #5a6268;
}

.fill-inputs {
  display: grid;
  gap: 20px;
}

.fill-item {
  display: grid;
  grid-template-columns: 120px 1fr auto;
  gap: 15px;
  align-items: center;
}

.fill-item label {
  font-weight: 600;
  color: #555;
}

.input {
  padding: 12px;
  border: 2px solid #e9ecef;
  border-radius: 8px;
  font-size: 1em;
  transition: border-color 0.3s ease;
}

.input:focus {
  outline: none;
  border-color: #667eea;
}

.btn-fill {
  background: #28a745;
  color: white;
  white-space: nowrap;
}

.btn-fill:hover:not(:disabled) {
  background: #218838;
}

.btn-clear {
  background: #dc3545;
  color: white;
  width: 100%;
  margin-top: 10px;
}

.btn-clear:hover {
  background: #c82333;
}

.messages {
  max-height: 200px;
  overflow-y: auto;
  margin-bottom: 15px;
  border: 1px solid #e9ecef;
  border-radius: 8px;
  padding: 10px;
  background: #f8f9fa;
}

.message {
  padding: 10px;
  margin-bottom: 8px;
  border-radius: 6px;
  border-left: 4px solid;
  animation: slideIn 0.3s ease;
}

.message.success {
  background: #d4edda;
  border-color: #28a745;
  color: #155724;
}

.message.error {
  background: #f8d7da;
  border-color: #dc3545;
  color: #721c24;
}

.message.info {
  background: #d1ecf1;
  border-color: #17a2b8;
  color: #0c5460;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(-10px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@media (max-width: 768px) {
  .machine-container {
    padding: 20px;
  }

  .title {
    font-size: 2em;
  }

  .fill-item {
    grid-template-columns: 1fr;
    gap: 10px;
  }

  .coffee-buttons {
    grid-template-columns: 1fr;
  }
}
</style>

