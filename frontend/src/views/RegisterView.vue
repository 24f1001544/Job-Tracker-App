<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../services/api'

const router = useRouter()
const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const errorMsg = ref('')

const handleRegister = async () => {
  if (password.value !== confirmPassword.value) {
    errorMsg.value = "Passwords don't match"
    return
  }

  try {
    await api.post('/auth/register', {
      email: email.value,
      password: password.value
    })
    
    // Automatically redirect to login on success
    router.push('/login')
  } catch (err) {
    errorMsg.value = err.response?.data?.message || 'Registration failed'
  }
}
</script>

<template>
  <div class="auth-container">
    <h2>Register</h2>
    <form @submit.prevent="handleRegister" class="auth-form">
      <div v-if="errorMsg" class="error">{{ errorMsg }}</div>
      
      <div class="form-group">
        <label for="email">Email</label>
        <input type="email" id="email" v-model="email" required />
      </div>
      
      <div class="form-group">
        <label for="password">Password</label>
        <input type="password" id="password" v-model="password" required />
      </div>

      <div class="form-group">
        <label for="confirm">Confirm Password</label>
        <input type="password" id="confirm" v-model="confirmPassword" required />
      </div>
      
      <button type="submit" class="btn">Register</button>
      <p>Already have an account? <router-link to="/login">Login here</router-link></p>
    </form>
  </div>
</template>

<style scoped>
.auth-container {
  max-width: 400px;
  margin: 4rem auto;
  padding: 2rem;
  background: var(--surface);
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.05);
}

h2 {
  text-align: center;
  color: var(--primary);
  margin-bottom: 1.5rem;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

input {
  padding: 0.5rem;
  border: 1px solid var(--border);
  border-radius: 4px;
}

.error {
  color: #dc2626;
  background-color: #fee2e2;
  padding: 0.5rem;
  border-radius: 4px;
  font-size: 0.9rem;
}
</style>
