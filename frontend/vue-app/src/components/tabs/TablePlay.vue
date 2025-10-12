<template>
  <div class="table-play-container">
    <!-- Left Panel - Problem Description -->
    <div class="problem-panel">
      <h2 class="text-xl font-bold mb-4">Problem Description</h2>
      <div class="problem-content" v-html="problemDescription"></div>
    </div>

    <!-- Right Panel - Bridge Table -->
    <div class="table-panel">
      <!-- North Hand -->
      <div class="hand north">
        <div class="hand-content">
          <div v-for="(cards, suit) in northHand" :key="suit" class="suit-group">
            <span :class="suitClass(suit)">{{ suitSymbol(suit) }}</span>
            <span v-for="card in cards" :key="card" class="card">{{ card }}</span>
          </div>
        </div>
      </div>

      <!-- East Hand -->
      <div class="hand east">
        <div class="hand-content">
          <div v-for="(cards, suit) in eastHand" :key="suit" class="suit-group">
            <span :class="suitClass(suit)">{{ suitSymbol(suit) }}</span>
            <span v-for="card in cards" :key="card" class="card">{{ card }}</span>
          </div>
        </div>
      </div>

      <!-- Playing Area -->
      <div class="playing-area">
        <div class="played-cards">
          <div v-for="(card, position) in playedCards" 
               :key="position" 
               :class="['played-card', position]">
            {{ card }}
          </div>
        </div>
      </div>

      <!-- West Hand -->
      <div class="hand west">
        <div class="hand-content">
          <div v-for="(cards, suit) in westHand" :key="suit" class="suit-group">
            <span :class="suitClass(suit)">{{ suitSymbol(suit) }}</span>
            <span 
              v-for="card in cards" 
              :key="card" 
              class="card" 
              :class="{
                'selectable': isUserTurn && isLegalPlay(suit, card),
                'selected': selectedCard && selectedCard.suit === suit && selectedCard.card === card
              }"
              @click="selectCard(suit, card)"
            >{{ card }}</span>
          </div>
        </div>
      </div>

      <!-- South Hand -->
      <div class="hand south">
        <div class="hand-content">
          <div v-for="(cards, suit) in southHand" :key="suit" class="suit-group">
            <span :class="suitClass(suit)">{{ suitSymbol(suit) }}</span>
            <span v-for="card in cards" :key="card" class="card">{{ card }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Principle Reveal Section -->
    <div class="principle-section" v-if="showPrinciple">
      <h3 class="text-lg font-bold mb-2">Defensive Principle</h3>
      <p>{{ principle }}</p>
    </div>

    <!-- Navigation Footer -->
    <div class="navigation-footer">
      <button @click="previousProblem" class="nav-button">Previous Problem</button>
      <button @click="nextProblem" class="nav-button">Next Problem</button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'TablePlay',
  data() {
    return {
      problemDescription: '',
      currentPlayer: 'west', // The current player's turn
      currentTrick: [], // Cards played in the current trick
      leadSuit: null, // The suit that was led in the current trick
      northHand: {
        spades: ['A', 'K', 'Q'],
        hearts: ['J', '10', '9'],
        diamonds: ['8', '7', '6'],
        clubs: ['5', '4', '3']
      },
      eastHand: {
        spades: ['J', '10', '9'],
        hearts: ['8', '7', '6'],
        diamonds: ['5', '4', '3'],
        clubs: ['2']
      },
      southHand: {
        spades: ['8', '7', '6'],
        hearts: ['5', '4', '3'],
        diamonds: ['2'],
        clubs: ['A', 'K', 'Q']
      },
      westHand: {
        spades: ['5', '4', '3'],
        hearts: ['2'],
        diamonds: ['A', 'K', 'Q'],
        clubs: ['J', '10', '9']
      },
      playedCards: {
        north: null,
        east: null,
        south: null,
        west: null
      },
      selectedCard: null,
      showPrinciple: false,
      principle: 'Example defensive principle will be shown here after play.',
      isUserTurn: true, // Whether it's the user's turn to play
      gameState: 'playing', // playing, waiting, completed
      trickHistory: [], // History of completed tricks
      playerPositions: ['north', 'east', 'south', 'west'],
      handVisible: {
        north: true,
        east: false,
        south: true,
        west: true
      }
    }
  },
  methods: {
    suitSymbol(suit) {
      const symbols = {
        spades: '♠',
        hearts: '♡',
        diamonds: '♢',
        clubs: '♣'
      }
      return symbols[suit]
    },
    suitClass(suit) {
      return {
        'text-black': suit === 'spades' || suit === 'clubs',
        'text-red-600': suit === 'hearts' || suit === 'diamonds'
      }
    },
    // Card selection and play methods
    selectCard(suit, card) {
      if (!this.isUserTurn || this.gameState !== 'playing') {
        return
      }

      if (!this.isLegalPlay(suit, card)) {
        return
      }

      this.selectedCard = { suit, card }
    },
    playSelectedCard() {
      if (!this.selectedCard || !this.isUserTurn) {
        return
      }

      const { suit, card } = this.selectedCard
      this.playCard(this.currentPlayer, suit, card)
      this.selectedCard = null
      this.isUserTurn = false
      this.processNextPlay()
    },
    isLegalPlay(suit, card) {
      // If this is the first card of the trick
      if (!this.leadSuit) {
        return true
      }

      // Must follow suit if possible
      if (suit !== this.leadSuit) {
        const hand = this[`${this.currentPlayer}Hand`]
        // Check if player has any cards in the lead suit
        if (hand[this.leadSuit] && hand[this.leadSuit].length > 0) {
          return false
        }
      }

      return true
    },
    playCard(player, suit, card) {
      // Remove card from player's hand
      const hand = this[`${player}Hand`]
      const index = hand[suit].indexOf(card)
      if (index > -1) {
        hand[suit].splice(index, 1)
      }

      // Add card to current trick
      this.currentTrick.push({ player, suit, card })
      this.playedCards[player] = { suit, card }

      // If this is the first card, set the lead suit
      if (!this.leadSuit) {
        this.leadSuit = suit
      }

      // Check if trick is complete
      if (this.currentTrick.length === 4) {
        this.completeTrick()
      }
    },
    completeTrick() {
      // Add current trick to history
      this.trickHistory.push([...this.currentTrick])

      // Determine trick winner
      const winner = this.determineTrickWinner()

      // Reset for next trick
      this.currentTrick = []
      this.leadSuit = null
      this.playedCards = {
        north: null,
        east: null,
        south: null,
        west: null
      }

      // Set up next trick
      this.currentPlayer = winner
      this.isUserTurn = winner === 'west'

      // Check if game is complete
      if (this.isGameComplete()) {
        this.gameState = 'completed'
        this.showPrinciple = true
      }
    },
    determineTrickWinner() {
      const leadCard = this.currentTrick[0]
      let winningCard = leadCard
      let winner = leadCard.player

      for (const play of this.currentTrick.slice(1)) {
        if (play.suit === winningCard.suit) {
          if (this.compareCards(play.card, winningCard.card) > 0) {
            winningCard = play
            winner = play.player
          }
        }
      }

      return winner
    },
    compareCards(card1, card2) {
      const cardValues = {
        'A': 14, 'K': 13, 'Q': 12, 'J': 11,
        '10': 10, '9': 9, '8': 8, '7': 7,
        '6': 6, '5': 5, '4': 4, '3': 3, '2': 2
      }
      return cardValues[card1] - cardValues[card2]
    },
    isGameComplete() {
      // Check if all hands are empty
      return this.playerPositions.every(pos => {
        const hand = this[`${pos}Hand`]
        return Object.values(hand).every(suit => suit.length === 0)
      })
    },
    processNextPlay() {
      if (!this.isUserTurn && this.gameState === 'playing') {
        // Simulate other players' moves
        setTimeout(() => {
          this.playComputerMove()
        }, 1000)
      }
    },
    playComputerMove() {
      const hand = this[`${this.currentPlayer}Hand`]
      let playableSuit = this.leadSuit
      let playableCards = []

      // If we must follow suit and have cards in that suit
      if (playableSuit && hand[playableSuit] && hand[playableSuit].length > 0) {
        playableCards = hand[playableSuit]
      } else {
        // Play from any suit
        for (const suit in hand) {
          if (hand[suit].length > 0) {
            playableSuit = suit
            playableCards = hand[suit]
            break
          }
        }
      }

      if (playableCards.length > 0) {
        // Play the first legal card
        const card = playableCards[0]
        this.playCard(this.currentPlayer, playableSuit, card)

        // Move to next player
        const currentIndex = this.playerPositions.indexOf(this.currentPlayer)
        const nextIndex = (currentIndex + 1) % 4
        this.currentPlayer = this.playerPositions[nextIndex]
        this.isUserTurn = this.currentPlayer === 'west'

        if (!this.isUserTurn) {
          this.processNextPlay()
        }
      }
    },
    previousProblem() {
      // TODO: Implement navigation to previous problem
    },
    nextProblem() {
      // TODO: Implement navigation to next problem
    }
  }
}
</script>

<style>
.table-play-container {
  @apply flex flex-col md:flex-row gap-4 p-4 min-h-screen bg-green-100;
}

.problem-panel {
  @apply w-full md:w-1/3 bg-white p-4 rounded-lg shadow;
}

.table-panel {
  @apply w-full md:w-2/3 bg-green-200 p-8 rounded-lg shadow relative;
  min-height: 600px;
}

.hand {
  @apply absolute bg-white p-4 rounded-lg shadow;
  width: 200px;
}

.north {
  @apply top-0 left-1/2 -translate-x-1/2;
}

.south {
  @apply bottom-0 left-1/2 -translate-x-1/2;
}

.east {
  @apply top-1/2 right-0 -translate-y-1/2;
}

.west {
  @apply top-1/2 left-0 -translate-y-1/2;
}

.playing-area {
  @apply absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2;
  width: 200px;
  height: 200px;
  @apply bg-green-300 rounded-lg;
}

.suit-group {
  @apply flex gap-2 items-center mb-1;
}

.navigation-footer {
  @apply mt-4 flex justify-between;
}

.nav-button {
  @apply px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600;
}

.principle-section {
  @apply mt-4 p-4 bg-white rounded-lg shadow;
}

.played-cards {
  @apply relative w-full h-full;
}

.played-card {
  @apply absolute p-2 bg-white rounded;
}

.played-card.north {
  @apply top-0 left-1/2 -translate-x-1/2;
}

.played-card.south {
  @apply bottom-0 left-1/2 -translate-x-1/2;
}

.played-card.east {
  @apply top-1/2 right-0 -translate-y-1/2;
}

.played-card.west {
  @apply top-1/2 left-0 -translate-y-1/2;
}

/* Card interaction styles */
.card {
  @apply px-1 cursor-default select-none;
}

.card.selectable {
  @apply cursor-pointer hover:bg-blue-100 hover:scale-110 transition-all duration-200;
}

.card.selected {
  @apply bg-blue-200 scale-110;
}

/* Game state indicators */
.current-player-indicator {
  @apply absolute -top-2 left-1/2 -translate-x-1/2 px-2 py-1 
         bg-blue-500 text-white text-sm rounded-full z-10;
}

.hand.active {
  @apply ring-2 ring-blue-500;
}

/* Trick animation */
.trick-complete-animation {
  animation: trickComplete 0.5s ease-out;
}

@keyframes trickComplete {
  0% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.1);
    opacity: 0.8;
  }
  100% {
    transform: scale(1);
    opacity: 1;
  }
}
</style>
