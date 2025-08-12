<template>
  <div class="home">
    <div class="welcome-section">
      <div class="welcome-header">
        <h1>Welcome to Bridge Learning Hub!</h1>
        <p v-if="authStore.user" class="greeting">Hello {{ authStore.user.username }}! 👋</p>
        <p class="subtitle">Ready to improve your bridge skills today?</p>
      </div>
    </div>

    <div class="main-content">
      <TabNavigation />
    </div>

    <div class="user-profile" v-if="showProfile">
      <div class="profile-card">
        <div class="profile-header">
          <h3>👤 Your Profile</h3>
          <button @click="toggleProfile" class="close-btn">✕</button>
        </div>
        <div class="profile-info" v-if="authStore.user">
          <div class="info-item">
            <span class="info-label">Email:</span>
            <span class="info-value">{{ authStore.user.email }}</span>
          </div>
          <div class="info-item">
            <span class="info-label">Username:</span>
            <span class="info-value">{{ authStore.user.username }}</span>
          </div>
          <div class="info-item">
            <span class="info-label">Member since:</span>
            <span class="info-value">{{ formatDate(authStore.user.created_at) }}</span>
          </div>
        </div>
      </div>
    </div>

    <button @click="toggleProfile" class="profile-toggle" title="View Profile">
      👤
    </button>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useAuthStore } from '../stores/auth'
import TabNavigation from '../components/TabNavigation.vue'

const authStore = useAuthStore()
const showProfile = ref(false)

const toggleProfile = () => {
  showProfile.value = !showProfile.value
}

const formatDate = (dateString) => {
  if (!dateString) return 'Recently'
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric' 
  })
}

onMounted(() => {
  authStore.initializeAuth()
})
</script>

<style scoped>
@import '../assets/css/views/Home.css';
</style>