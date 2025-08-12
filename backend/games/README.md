# Bridge Games API

This module provides Pydantic models and a REST API for managing bridge game data loaded from YAML files.

## Features

- **Pydantic Models**: Type-safe representation of bridge games, hands, bidding, and play sequences
- **YAML Loading**: Automatic loading and parsing of game data from YAML files
- **REST API**: FastAPI endpoints for accessing games via HTTP
- **Caching**: In-memory caching for improved performance
- **Filtering**: Filter games by difficulty level

## Models

### Core Models

- **`Game`**: Complete bridge game with all components
- **`PlayerHands`**: All four players' card hands (North, East, South, West)
- **`PlayerHand`**: Individual player's hand
- **`Bidding`**: Complete bidding sequence with individual actions
- **`BiddingAction`**: Single bid by a player
- **`Lead`**: Opening lead information
- **`PlayByTrick`**: Individual trick play with cards and winner
- **`DifficultyLevel`**: Enum for game difficulty (beginner, intermediate, advanced)
- **`Player`**: Enum for bridge positions (north, east, south, west)

### Example YAML Structure

```yaml
gameId: game-001
title: A Beginner's Lead Against a Notrump Contract
difficulty: beginner
description: Learn the fundamentals of leading a low card from a long suit against a 3NT contract.
players:
  north:
    hand: ["S A", "S K", "S 6", "H J", "H 10", "D K", "D J", "D 9", "C 7", "C 6", "C 5", "C 4", "C 3"]
  east:
    hand: ["S 9", "S 8", "S 7", "H A", "H Q", "H 8", "D Q", "D 8", "D 6", "D 5", "C A", "C K", "C J"]
  south:
    hand: ["S Q", "S J", "S 5", "S 4", "S 3", "H K", "H 9", "H 7", "H 6", "D A", "D 10", "C 10", "C 9"]
  west:
    hand: ["S 10", "S 2", "H 5", "H 4", "H 3", "H 2", "D 7", "D 4", "D 3", "D 2", "C Q", "C 8", "C 2"]
bidding:
  - player: south
    bid: 1NT
  - player: west
    bid: Pass
  - player: north
    bid: 3NT
  - player: east
    bid: Pass
  - player: south
    bid: Pass
  - player: west
    bid: Pass
contract: 3NT
declarer: south
lead:
  player: west
  card: H 5
playByTrick:
  - trickNumber: 1
    cardsPlayed: ["H 5", "H 10", "H K", "H A"]
    winner: east
    explanation: West's lead of the fourth-highest from their longest and strongest suit (Hearts) is a standard opening. East wins with the Ace, setting up a winning sequence for their side.
gameExplanation: The theme of this game is how defenders can establish a long suit to defeat a notrump contract.
```

## API Endpoints

### Games Router (`/games`)

- **`GET /games/`** - Get all available games
- **`GET /games/ids`** - Get list of all game IDs
- **`GET /games/{game_id}`** - Get specific game by ID
- **`GET /games/difficulty/{difficulty}`** - Get games by difficulty level
- **`POST /games/reload`** - Reload all games from filesystem

### Example Usage

```python
from games import games_manager, Game

# Load a specific game
game = games_manager.load_game_from_yaml('path/to/game.yaml')

# Get game by ID
game = games_manager.get_game('game-001')

# Get all games
all_games = games_manager.get_all_games()

# Get games by difficulty
beginner_games = games_manager.get_games_by_difficulty(DifficultyLevel.BEGINNER)
```

### HTTP Examples

```bash
# Get all games
curl http://localhost:8000/games/

# Get specific game
curl http://localhost:8000/games/game-001

# Get beginner games only
curl http://localhost:8000/games/difficulty/beginner

# Reload games from filesystem
curl -X POST http://localhost:8000/games/reload
```

## File Structure

Games are loaded from the `data/` directory and its subdirectories. The system automatically scans for `.yaml` files and loads them as games.

Current structure:
```
games/
├── data/
│   ├── card_play/
│   │   └── game-001.yaml
│   └── bidding/
│       └── (future bidding games)
├── games_mgr.py       # Core models and manager
├── router.py          # FastAPI routes
├── __init__.py        # Package exports
└── README.md          # This file
```

## Dependencies

- `pydantic>=2.5.0` - Data validation and settings management
- `PyYAML>=6.0.1` - YAML parsing
- `fastapi` - Web framework (already included)

## Error Handling

The API provides comprehensive error handling:

- **404**: Game not found
- **500**: Server errors (YAML parsing, file system issues)
- **422**: Validation errors (malformed data)

All errors include descriptive messages to help with debugging.

## Performance Notes

- Games are cached in memory after first load
- Use the `/games/reload` endpoint to refresh cache from filesystem
- YAML files are only parsed once unless explicitly reloaded
- Large numbers of games should load efficiently due to caching strategy