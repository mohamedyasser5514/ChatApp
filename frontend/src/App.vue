<script setup>
import { ref, onMounted } from 'vue'

// Reactive state variables for UI data binding
const username = ref('')
const isConnected = ref(false)
const messageInput = ref('')
const messages = ref([])

// Global reference for the WebSocket instance
let ws = null 

const connectToChat = () => {
  if (!username.value.trim()) return

  /**
   * DYNAMIC WEBSOCKET URL:
   * window.location.hostname automatically detects the current IP or domain
   * (e.g., 'localhost' or '192.168.1.5') so manual IP configuration is no longer needed.
   */
  const wsUrl = `ws://${window.location.hostname}:8000/ws/${username.value}`
  
  // Initialize the persistent WebSocket connection
  ws = new WebSocket(wsUrl)

  // Event Listener: Triggered when the socket handshake is successful
  ws.onopen = () => {
    isConnected.value = true
  }

  // Event Listener: Triggered whenever a data payload is routed from the server
  ws.onmessage = (event) => {
    // Append the incoming data to the reactive messages array
    messages.value.push(event.data)
  }

  // Event Listener: Handles connection drops or server shutdowns
  ws.onclose = () => {
    isConnected.value = false
    messages.value.push("⚠️ Connection terminated by server.")
  }
}

const sendMessage = () => {
  // Validate input and ensure the socket channel is active
  if (!messageInput.value.trim() || !ws) return
  
  // Transmit the string payload directly through the socket stream
  ws.send(messageInput.value)
  
  // Reset the input buffer
  messageInput.value = '' 
}
</script>

<template>
  <div class="chat-container">
    <h1 class="title">LAN Chat</h1>

    <!-- Login Screen -->
    <div v-if="!isConnected" class="login-box">
      <input 
        v-model="username" 
        @keyup.enter="connectToChat" 
        placeholder="Enter your name..." 
        class="input-field" 
      />
      <button @click="connectToChat" class="btn">Join Chat</button>
    </div>

    <!-- Active Chat Screen -->
    <div v-else class="chat-box">
      <div class="messages">
        <p v-for="(msg, index) in messages" :key="index" class="msg-bubble">
          {{ msg }}
        </p>
      </div>
      
      <div class="input-area">
        <input 
          v-model="messageInput" 
          @keyup.enter="sendMessage" 
          placeholder="Type a message..." 
          class="input-field" 
        />
        <button @click="sendMessage" class="btn">Send</button>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* Minimalist Dark Mode Palette */
:root {
  --bg-color: #121212;
  --surface-color: #1e1e1e;
  --text-primary: #e0e0e0;
  --accent-color: #bb86fc;
}

.chat-container {
  max-width: 600px;
  margin: 2rem auto;
  font-family: system-ui, -apple-system, sans-serif;
  color: #e0e0e0;
  background-color: #121212;
  border-radius: 12px;
  padding: 1.5rem;
  box-shadow: 0 8px 24px rgba(0,0,0,0.5);
}

.title { 
  text-align: center; 
  color: #bb86fc; 
  margin-bottom: 1.5rem; 
}

.login-box, .input-area {
  display: flex;
  gap: 0.5rem;
}

.input-field {
  flex: 1;
  padding: 0.75rem;
  border-radius: 8px;
  border: 1px solid #333;
  background-color: #1e1e1e;
  color: #e0e0e0;
  outline: none;
}
.input-field:focus { 
  border-color: #bb86fc; 
}

.btn {
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  border: none;
  background-color: #bb86fc;
  color: #121212;
  font-weight: bold;
  cursor: pointer;
}
.btn:hover { 
  background-color: #9965f4; 
}

.chat-box {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.messages {
  height: 400px;
  overflow-y: auto;
  background-color: #1e1e1e;
  padding: 1rem;
  border-radius: 8px;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.msg-bubble {
  background-color: #2c2c2c;
  padding: 0.5rem 1rem;
  border-radius: 16px;
  width: fit-content;
  margin: 0;
  word-break: break-all;
}
</style>