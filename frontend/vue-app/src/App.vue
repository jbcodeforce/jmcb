<template>
  <div id="app">
    <nav class="navbar">
      <div class="nav-brand">
        <h2>JMCB Bridge Learning Hub</h2>
      </div>
      <div class="nav-links">
        <router-link v-if="!authStore.isAuthenticated" to="/login" class="nav-link">Login</router-link>
        <router-link v-if="!authStore.isAuthenticated" to="/register" class="nav-link">Register</router-link>
        <span v-if="authStore.isAuthenticated" class="welcome">Welcome, {{ authStore.user?.username }}</span>
        <button v-if="authStore.isAuthenticated" @click="logout" class="logout-btn">Logout</button>
      </div>
    </nav>
    <main class="main-content">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { useAuthStore } from './stores/auth'

const authStore = useAuthStore()

const logout = () => {
  authStore.logout()
}
</script>

<style scoped>
@import './assets/css/components/App.css';
</style>