<template>
  <div class="learn-bidding">
    <div class="tab-header">
      <h2>📚 Learn Bidding</h2>
      <p class="tab-description">
        Master the art of bridge bidding with interactive lessons and practice
      </p>
    </div>

    <div class="learning-sections">
      <div class="section-card" @click="startSection('basics')">
        <div class="section-icon">🏁</div>
        <h3>Bidding Basics</h3>
        <p>Learn the fundamentals of bridge bidding</p>
        <div class="section-progress">
          <div class="progress-bar">
            <div class="progress-fill" style="width: 85%"></div>
          </div>
          <span class="progress-text">85% Complete</span>
        </div>
        <ul class="lesson-list">
          <li class="lesson-item completed">✓ Point Count System</li>
          <li class="lesson-item completed">✓ Opening Bids</li>
          <li class="lesson-item completed">✓ Response to 1NT</li>
          <li class="lesson-item current">→ Suit Responses</li>
          <li class="lesson-item">○ Rebids</li>
        </ul>
      </div>

      <div class="section-card" @click="startSection('conventions')">
        <div class="section-icon">🎯</div>
        <h3>Bidding Conventions</h3>
        <p>Popular conventions and their applications</p>
        <div class="section-progress">
          <div class="progress-bar">
            <div class="progress-fill" style="width: 45%"></div>
          </div>
          <span class="progress-text">45% Complete</span>
        </div>
        <ul class="lesson-list">
          <li class="lesson-item completed">✓ Stayman Convention</li>
          <li class="lesson-item completed">✓ Jacoby Transfers</li>
          <li class="lesson-item current">→ Blackwood 4NT</li>
          <li class="lesson-item">○ Gerber Convention</li>
          <li class="lesson-item">○ Negative Doubles</li>
        </ul>
      </div>

      <div class="section-card" @click="startSection('competitive')">
        <div class="section-icon">⚔️</div>
        <h3>Competitive Bidding</h3>
        <p>Bidding when opponents interfere</p>
        <div class="section-progress">
          <div class="progress-bar">
            <div class="progress-fill" style="width: 20%"></div>
          </div>
          <span class="progress-text">20% Complete</span>
        </div>
        <ul class="lesson-list">
          <li class="lesson-item completed">✓ Overcalls</li>
          <li class="lesson-item current">→ Takeout Doubles</li>
          <li class="lesson-item">○ Penalty Doubles</li>
          <li class="lesson-item">○ Balancing</li>
          <li class="lesson-item">○ Preemptive Bids</li>
        </ul>
      </div>

      <div class="section-card" @click="startSection('advanced')">
        <div class="section-icon">🧠</div>
        <h3>Advanced Concepts</h3>
        <p>High-level bidding theory and techniques</p>
        <div class="section-progress">
          <div class="progress-bar">
            <div class="progress-fill" style="width: 0%"></div>
          </div>
          <span class="progress-text">Not Started</span>
        </div>
        <ul class="lesson-list">
          <li class="lesson-item">○ Slam Bidding</li>
          <li class="lesson-item">○ Control Bidding</li>
          <li class="lesson-item">○ Roman Key Card</li>
          <li class="lesson-item">○ Splinter Bids</li>
          <li class="lesson-item">○ 2/1 Game Force</li>
        </ul>
      </div>
    </div>

    <div class="practice-section">
      <h3>🎯 Practice Modes</h3>
      <div class="practice-options">
        <div class="practice-card" @click="startPractice('quiz')">
          <div class="practice-icon">❓</div>
          <h4>Bidding Quiz</h4>
          <p>Test your knowledge with interactive questions</p>
          <button class="practice-button">Start Quiz</button>
        </div>

        <div class="practice-card" @click="startPractice('scenarios')">
          <div class="practice-icon">🎭</div>
          <h4>Bidding Scenarios</h4>
          <p>Practice with realistic bidding situations</p>
          <button class="practice-button">Try Scenarios</button>
        </div>

        <div class="practice-card" @click="startPractice('challenge')">
          <div class="practice-icon">🏆</div>
          <h4>Daily Challenge</h4>
          <p>Today's special bidding problem</p>
          <button class="practice-button">Take Challenge</button>
        </div>
      </div>
    </div>

    <div class="achievements">
      <h3>🏅 Your Achievements</h3>
      <div class="achievement-grid">
        <div class="achievement-badge earned">
          <span class="badge-icon">🌟</span>
          <span class="badge-text">Bidding Rookie</span>
        </div>
        <div class="achievement-badge earned">
          <span class="badge-icon">🎯</span>
          <span class="badge-text">Convention Master</span>
        </div>
        <div class="achievement-badge">
          <span class="badge-icon">⚔️</span>
          <span class="badge-text">Competitive Bidder</span>
        </div>
        <div class="achievement-badge">
          <span class="badge-icon">🧠</span>
          <span class="badge-text">Bidding Expert</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const startSection = (sectionId) => {
  alert(`Starting ${sectionId} section! (Learning interface would open here)`)
}

const startPractice = (practiceType) => {
  alert(`Starting ${practiceType} practice! (Practice interface would open here)`)
}
</script>

<style scoped>
@import '../../assets/css/views/LearnBidding.css';
</style>