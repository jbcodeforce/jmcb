"""
Bridge Game Manager with Pydantic models for handling game data.
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from enum import Enum
import yaml
import os
from pathlib import Path


class DifficultyLevel(str, Enum):
    """Difficulty levels for bridge games."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class Player(str, Enum):
    """Bridge players in standard positions."""
    NORTH = "north"
    EAST = "east"
    SOUTH = "south"
    WEST = "west"


class PlayerHand(BaseModel):
    """Represents a player's hand of cards."""
    hand: List[str] = Field(..., description="List of cards in the format 'S A', 'H K', etc.")

    class Config:
        json_schema_extra = {
            "example": {
                "hand": ["S A", "S K", "H Q", "H J", "D 10", "D 9", "C A", "C K"]
            }
        }


class PlayerHands(BaseModel):
    """Represents all four players' hands."""
    north: PlayerHand
    east: PlayerHand
    south: PlayerHand
    west: PlayerHand

    class Config:
        json_schema_extra = {
            "example": {
                "north": {"hand": ["S A", "S K", "H Q"]},
                "east": {"hand": ["S Q", "S J", "H A"]},
                "south": {"hand": ["S 10", "S 9", "H K"]},
                "west": {"hand": ["S 8", "S 7", "H J"]}
            }
        }


class BiddingAction(BaseModel):
    """Represents a single bidding action."""
    player: Player = Field(..., description="The player making the bid")
    bid: str = Field(..., description="The bid made (e.g., '1NT', 'Pass', '3NT')")

    class Config:
        json_schema_extra = {
            "example": {
                "player": "south",
                "bid": "1NT"
            }
        }


class Bidding(BaseModel):
    """Represents the complete bidding sequence."""
    sequence: List[BiddingAction] = Field(..., description="The sequence of bidding actions")

    @classmethod
    def from_list(cls, bidding_list: List[Dict[str, str]]) -> 'Bidding':
        """Create Bidding from a list of dictionaries."""
        actions = [BiddingAction(**action) for action in bidding_list]
        return cls(sequence=actions)

    class Config:
        json_schema_extra = {
            "example": {
                "sequence": [
                    {"player": "south", "bid": "1NT"},
                    {"player": "west", "bid": "Pass"},
                    {"player": "north", "bid": "3NT"},
                    {"player": "east", "bid": "Pass"}
                ]
            }
        }


class Lead(BaseModel):
    """Represents the opening lead."""
    player: Player = Field(..., description="The player making the lead")
    card: str = Field(..., description="The card led")

    class Config:
        json_schema_extra = {
            "example": {
                "player": "west",
                "card": "H 5"
            }
        }


class PlayByTrick(BaseModel):
    """Represents the play of a single trick."""
    trickNumber: int = Field(..., description="The trick number")
    cardsPlayed: List[str] = Field(..., description="Cards played in order (4 cards)")
    winner: Player = Field(..., description="The player who won the trick")
    explanation: Optional[str] = Field(None, description="Explanation of the trick play")

    class Config:
        json_schema_extra = {
            "example": {
                "trickNumber": 1,
                "cardsPlayed": ["H 5", "H 10", "H K", "H A"],
                "winner": "east",
                "explanation": "East wins with the Ace of Hearts"
            }
        }


class Game(BaseModel):
    """Represents a complete bridge game with all its components."""
    gameId: str = Field(..., description="Unique identifier for the game")
    title: str = Field(..., description="Title of the game")
    difficulty: DifficultyLevel = Field(..., description="Difficulty level")
    description: str = Field(..., description="Description of the game scenario")
    players: PlayerHands = Field(..., description="All four players' hands")
    bidding: Bidding = Field(..., description="The bidding sequence")
    contract: str = Field(..., description="The final contract")
    declarer: Player = Field(..., description="The declarer")
    lead: Lead = Field(..., description="The opening lead")
    playByTrick: List[PlayByTrick] = Field(..., description="The play of each trick")
    gameExplanation: Optional[str] = Field(None, description="Overall explanation of the game")

    @classmethod
    def from_yaml_dict(cls, data: Dict[str, Any]) -> 'Game':
        """Create a Game instance from YAML dictionary data."""
        # Convert players data to PlayerHands
        players_data = data['players']
        players = PlayerHands(
            north=PlayerHand(**players_data['north']),
            east=PlayerHand(**players_data['east']),
            south=PlayerHand(**players_data['south']),
            west=PlayerHand(**players_data['west'])
        )
        
        # Convert bidding data
        bidding = Bidding.from_list(data['bidding'])
        
        # Convert lead data
        lead = Lead(**data['lead'])
        
        # Convert playByTrick data
        play_by_trick = [PlayByTrick(**trick) for trick in data['playByTrick']]
        
        return cls(
            gameId=data['gameId'],
            title=data['title'],
            difficulty=data['difficulty'],
            description=data['description'],
            players=players,
            bidding=bidding,
            contract=data['contract'],
            declarer=data['declarer'],
            lead=lead,
            playByTrick=play_by_trick,
            gameExplanation=data.get('gameExplanation')
        )

    class Config:
        json_schema_extra = {
            "example": {
                "gameId": "game-001",
                "title": "A Beginner's Lead Against a Notrump Contract",
                "difficulty": "beginner",
                "description": "Learn the fundamentals of leading a low card from a long suit against a 3NT contract.",
                "contract": "3NT",
                "declarer": "south"
            }
        }


class GamesManager:
    """Manager class for loading and retrieving bridge games."""
    
    def __init__(self, games_data_path: str = None):
        """
        Initialize the GamesManager.
        
        Args:
            games_data_path: Path to the games data directory. If None, uses default path.
        """
        if games_data_path is None:
            # Default to the games data directory relative to this file
            current_dir = Path(__file__).parent
            games_data_path = current_dir / "data"
        
        self.games_data_path = Path(games_data_path)
        self._games_cache: Dict[str, Game] = {}
    
    def load_game_from_yaml(self, yaml_file_path: str) -> Game:
        """
        Load a single game from a YAML file.
        
        Args:
            yaml_file_path: Path to the YAML file
            
        Returns:
            Game: The loaded game object
            
        Raises:
            FileNotFoundError: If the YAML file doesn't exist
            yaml.YAMLError: If the YAML file is malformed
            ValueError: If the YAML data doesn't match the expected schema
        """
        file_path = Path(yaml_file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Game file not found: {yaml_file_path}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                yaml_data = yaml.safe_load(file)
            
            game = Game.from_yaml_dict(yaml_data)
            return game
            
        except yaml.YAMLError as e:
            raise yaml.YAMLError(f"Error parsing YAML file {yaml_file_path}: {e}")
        except Exception as e:
            raise ValueError(f"Error creating Game object from {yaml_file_path}: {e}")
    
    def load_all_games(self) -> Dict[str, Game]:
        """
        Load all games from the games data directory.
        
        Returns:
            Dict[str, Game]: Dictionary mapping game IDs to Game objects
        """
        games = {}
        
        # Look for YAML files in all subdirectories
        for yaml_file in self.games_data_path.rglob("*.yaml"):
            try:
                game = self.load_game_from_yaml(str(yaml_file))
                games[game.gameId] = game
                self._games_cache[game.gameId] = game
            except Exception as e:
                print(f"Warning: Failed to load game from {yaml_file}: {e}")
                continue
        
        return games
    
    def get_game(self, game_id: str) -> Optional[Game]:
        """
        Get a game by its ID.
        
        Args:
            game_id: The game ID to retrieve
            
        Returns:
            Game: The game object if found, None otherwise
        """
        # Check cache first
        if game_id in self._games_cache:
            return self._games_cache[game_id]
        
        # Try to load from file if not in cache
        self.load_all_games()
        return self._games_cache.get(game_id)
    
    def get_all_games(self) -> Dict[str, Game]:
        """
        Get all available games.
        
        Returns:
            Dict[str, Game]: Dictionary mapping game IDs to Game objects
        """
        if not self._games_cache:
            self.load_all_games()
        return self._games_cache.copy()
    
    def get_games_by_difficulty(self, difficulty: DifficultyLevel) -> List[Game]:
        """
        Get all games of a specific difficulty level.
        
        Args:
            difficulty: The difficulty level to filter by
            
        Returns:
            List[Game]: List of games matching the difficulty level
        """
        all_games = self.get_all_games()
        return [game for game in all_games.values() if game.difficulty == difficulty]
    
    def get_game_ids(self) -> List[str]:
        """
        Get a list of all available game IDs.
        
        Returns:
            List[str]: List of game IDs
        """
        all_games = self.get_all_games()
        return list(all_games.keys())


# Global instance for use in FastAPI routes
games_manager = GamesManager()
