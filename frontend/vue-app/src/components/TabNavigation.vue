<template>
  <div class="tab-navigation">
    <div class="tab-header">
      <button
        v-for="tab in tabs"
        :key="tab.id"
        @click="activeTab = tab.id"
        :class="['tab-button', { active: activeTab === tab.id }]"
      >
        <span class="tab-icon">{{ tab.icon }}</span>
        <span class="tab-label">{{ tab.label }}</span>
      </button>
    </div>
    
    <div class="tab-content">
      <component :is="currentTabComponent" />
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import LearnBidding from './tabs/LearnBidding.vue'
import LearnCardPlay from './tabs/LearnCardPlay.vue'
import TablePlay from './tabs/TablePlay.vue'

const activeTab = ref('play')

const tabs = [
  {
    id: 'bidding',
    label: 'Learn Bidding',
    icon: '📚',
    component: 'LearnBidding'
  },
  {
    id: 'cardplay',
    label: 'Learn Card Play',
    icon: '🃏',
    component: 'LearnCardPlay'
  },
  {
    id: 'table',
    label: 'Table Play',
    icon: '🎮',
    component: 'TablePlay'
  }
]

const currentTabComponent = computed(() => {
  const tab = tabs.find(t => t.id === activeTab.value)
  return tab ? tab.component : 'LearnCardPlay'
})
</script>

<style scoped>
@import '../assets/css/components/TabNavigation.css';
</style>