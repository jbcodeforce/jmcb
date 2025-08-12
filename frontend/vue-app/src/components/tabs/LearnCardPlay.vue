<template>
  <div class="learn-card-play">
    <div class="tab-header">
      <h2>🃏 Learn Card Play</h2>
      <p class="tab-description">
        Master declarer play and defensive techniques with hands-on practice
      </p>
    </div>

    <div class="play-categories">
      <div class="category-section">
        <h3>🎯 Declarer Play</h3>
        <div class="skill-cards">
          <div class="skill-card" @click="startSkill('finesses')">
            <div class="skill-icon">✨</div>
            <h4>Finesses</h4>
            <p>Master the art of the finesse</p>
            <div class="skill-level">
              <span class="level-indicator beginner">Beginner</span>
              <span class="completion">8/12 lessons</span>
            </div>
          </div>

          <div class="skill-card" @click="startSkill('entries')">
            <div class="skill-icon">🔗</div>
            <h4>Entry Management</h4>
            <p>Learn to manage entries between hands</p>
            <div class="skill-level">
              <span class="level-indicator intermediate">Intermediate</span>
              <span class="completion">3/10 lessons</span>
            </div>
          </div>

          <div class="skill-card" @click="startSkill('elimination')">
            <div class="skill-icon">🎪</div>
            <h4>Elimination Play</h4>
            <p>Force opponents into unfavorable positions</p>
            <div class="skill-level">
              <span class="level-indicator advanced">Advanced</span>
              <span class="completion">0/8 lessons</span>
            </div>
          </div>

          <div class="skill-card" @click="startSkill('safety')">
            <div class="skill-icon">🛡️</div>
            <h4>Safety Plays</h4>
            <p>Protect your contract against bad breaks</p>
            <div class="skill-level">
              <span class="level-indicator intermediate">Intermediate</span>
              <span class="completion">5/9 lessons</span>
            </div>
          </div>
        </div>
      </div>

      <div class="category-section">
        <h3>🛡️ Defensive Play</h3>
        <div class="skill-cards">
          <div class="skill-card" @click="startSkill('leads')">
            <div class="skill-icon">🚀</div>
            <h4>Opening Leads</h4>
            <p>Choose the best card to start defense</p>
            <div class="skill-level">
              <span class="level-indicator beginner">Beginner</span>
              <span class="completion">6/8 lessons</span>
            </div>
          </div>

          <div class="skill-card" @click="startSkill('signals')">
            <div class="skill-icon">📡</div>
            <h4>Defensive Signals</h4>
            <p>Communicate with your partner</p>
            <div class="skill-level">
              <span class="level-indicator intermediate">Intermediate</span>
              <span class="completion">4/12 lessons</span>
            </div>
          </div>

          <div class="skill-card" @click="startSkill('counting')">
            <div class="skill-icon">🧮</div>
            <h4>Card Counting</h4>
            <p>Track cards to make better decisions</p>
            <div class="skill-level">
              <span class="level-indicator advanced">Advanced</span>
              <span class="completion">2/15 lessons</span>
            </div>
          </div>

          <div class="skill-card" @click="startSkill('discarding')">
            <div class="skill-icon">🗑️</div>
            <h4>Discarding</h4>
            <p>Choose the right cards to throw away</p>
            <div class="skill-level">
              <span class="level-indicator intermediate">Intermediate</span>
              <span class="completion">7/10 lessons</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="interactive-features">
      <h3>🎮 Interactive Features</h3>
      <div class="feature-grid">
        <div class="feature-card" @click="openFeature('simulator')">
          <div class="feature-icon">🎯</div>
          <h4>Play Simulator</h4>
          <p>Practice specific card play situations with instant feedback</p>
          <div class="feature-stats">
            <span>500+ scenarios</span>
          </div>
        </div>

        <div class="feature-card" @click="openFeature('analyzer')">
          <div class="feature-icon">📊</div>
          <h4>Hand Analyzer</h4>
          <p>Analyze hands and discover optimal play lines</p>
          <div class="feature-stats">
            <span>Double dummy solver</span>
          </div>
        </div>

        <div class="feature-card" @click="openFeature('trainer')">
          <div class="feature-icon">🏋️</div>
          <h4>Technique Trainer</h4>
          <p>Focused practice on specific card play techniques</p>
          <div class="feature-stats">
            <span>Adaptive difficulty</span>
          </div>
        </div>

        <div class="feature-card" @click="openFeature('puzzles')">
          <div class="feature-icon">🧩</div>
          <h4>Daily Puzzles</h4>
          <p>Challenge yourself with expert-level card play problems</p>
          <div class="feature-stats">
            <span>New puzzle daily</span>
          </div>
        </div>
      </div>
    </div>

    <div class="progress-tracking">
      <h3>📈 Your Progress</h3>
      <div class="progress-overview">
        <div class="progress-stat">
          <div class="stat-circle">
            <svg class="progress-ring" width="60" height="60">
              <circle
                class="progress-ring-background"
                cx="30" cy="30" r="25"
                fill="transparent"
                stroke="rgba(103, 126, 234, 0.1)"
                stroke-width="4"
              />
              <circle
                class="progress-ring-fill"
                cx="30" cy="30" r="25"
                fill="transparent"
                stroke="#667eea"
                stroke-width="4"
                stroke-dasharray="157"
                stroke-dashoffset="94"
                transform="rotate(-90 30 30)"
              />
            </svg>
            <div class="stat-number">40%</div>
          </div>
          <div class="stat-label">Overall Progress</div>
        </div>

        <div class="progress-stat">
          <div class="stat-circle">
            <svg class="progress-ring" width="60" height="60">
              <circle
                class="progress-ring-background"
                cx="30" cy="30" r="25"
                fill="transparent"
                stroke="rgba(103, 126, 234, 0.1)"
                stroke-width="4"
              />
              <circle
                class="progress-ring-fill"
                cx="30" cy="30" r="25"
                fill="transparent"
                stroke="#15803d"
                stroke-width="4"
                stroke-dasharray="157"
                stroke-dashoffset="47"
                transform="rotate(-90 30 30)"
              />
            </svg>
            <div class="stat-number">70%</div>
          </div>
          <div class="stat-label">Declarer Play</div>
        </div>

        <div class="progress-stat">
          <div class="stat-circle">
            <svg class="progress-ring" width="60" height="60">
              <circle
                class="progress-ring-background"
                cx="30" cy="30" r="25"
                fill="transparent"
                stroke="rgba(103, 126, 234, 0.1)"
                stroke-width="4"
              />
              <circle
                class="progress-ring-fill"
                cx="30" cy="30" r="25"
                fill="transparent"
                stroke="#dc2626"
                stroke-width="4"
                stroke-dasharray="157"
                stroke-dashoffset="125"
                transform="rotate(-90 30 30)"
              />
            </svg>
            <div class="stat-number">20%</div>
          </div>
          <div class="stat-label">Defense</div>
        </div>

        <div class="progress-stat">
          <div class="stat-number-large">42</div>
          <div class="stat-label">Lessons Completed</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const startSkill = (skillId) => {
  alert(`Starting ${skillId} skill training! (Skill interface would open here)`)
}

const openFeature = (featureId) => {
  alert(`Opening ${featureId} feature! (Feature interface would open here)`)
}
</script>

<style scoped>
@import '../../assets/css/views/LearnCardPlay.css';
</style>