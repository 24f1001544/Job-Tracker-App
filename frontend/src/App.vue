<script setup>
import { RouterView, useRouter } from 'vue-router'
import { ref } from 'vue'

const router = useRouter()
const isLoggedIn = ref(!!localStorage.getItem('token'))

const logout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('email')
  isLoggedIn.value = false
  router.push('/login')
}

// Update login state when route changes
router.afterEach(() => {
  isLoggedIn.value = !!localStorage.getItem('token')
})
</script>

<template>
  <header>
    <nav class="navbar">
      <div class="logo">Job Tracker</div>
      <div class="nav-links">
        <template v-if="isLoggedIn">
          <router-link to="/dashboard">Dashboard</router-link>
          <a href="#" @click.prevent="logout">Logout</a>
        </template>
        <template v-else>
          <router-link to="/login">Login</router-link>
          <router-link to="/register">Register</router-link>
        </template>
      </div>
    </nav>
  </header>

  <main>
    <RouterView />
  </main>
</template>

<style>
/* Global Styles */
:root {
  --primary: #4f46e5;
  --bg: #f3f4f6;
  --text: #1f2937;
  --surface: #ffffff;
  --border: #e5e7eb;
}

body {
  margin: 0;
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  background-color: var(--bg);
  color: var(--text);
  line-height: 1.5;
}

.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 2rem;
  background-color: var(--surface);
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.logo {
  font-size: 1.5em;
  font-weight: bold;
  color: var(--primary);
}

.nav-links a {
  margin-left: 1.5rem;
  text-decoration: none;
  color: var(--text);
  font-weight: 500;
  transition: color 0.2s;
}

.nav-links a:hover, .nav-links a.router-link-active {
  color: var(--primary);
}

main {
  max-width: 1200px;
  margin: 2rem auto;
  padding: 0 1rem;
}

input, select, textarea, button {
  font-family: inherit;
  font-size: 1rem;
}

.btn {
  background-color: var(--primary);
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
  transition: background-color 0.2s;
}

.btn:hover {
  background-color: #4338ca;
}
</style>
