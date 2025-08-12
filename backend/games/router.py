"""
FastAPI router for bridge games endpoints.
"""

from typing import List, Dict, Optional
from fastapi import APIRouter, HTTPException, Query
from .games_mgr import games_manager, Game, DifficultyLevel

router = APIRouter(prefix="/games", tags=["games"])


@router.get("/", response_model=Dict[str, Game])
async def get_all_games():
    """
    Get all available games.
    
    Returns:
        Dict[str, Game]: Dictionary mapping game IDs to Game objects
    """
    try:
        games = games_manager.get_all_games()
        return games
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading games: {str(e)}")


@router.get("/ids", response_model=List[str])
async def get_game_ids():
    """
    Get a list of all available game IDs.
    
    Returns:
        List[str]: List of game IDs
    """
    try:
        return games_manager.get_game_ids()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading game IDs: {str(e)}")


@router.get("/{game_id}", response_model=Game)
async def get_game(game_id: str):
    """
    Get a specific game by its ID.
    
    Args:
        game_id: The game ID to retrieve
        
    Returns:
        Game: The game object
        
    Raises:
        HTTPException: If the game is not found
    """
    game = games_manager.get_game(game_id)
    if game is None:
        raise HTTPException(status_code=404, detail=f"Game with ID '{game_id}' not found")
    return game


@router.get("/difficulty/{difficulty}", response_model=List[Game])
async def get_games_by_difficulty(difficulty: DifficultyLevel):
    """
    Get all games of a specific difficulty level.
    
    Args:
        difficulty: The difficulty level to filter by
        
    Returns:
        List[Game]: List of games matching the difficulty level
    """
    try:
        games = games_manager.get_games_by_difficulty(difficulty)
        return games
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading games by difficulty: {str(e)}")


@router.post("/reload")
async def reload_games():
    """
    Reload all games from the file system.
    This clears the cache and reloads all games.
    
    Returns:
        Dict: Status message with count of loaded games
    """
    try:
        # Clear the cache
        games_manager._games_cache.clear()
        
        # Reload all games
        games = games_manager.load_all_games()
        
        return {
            "status": "success",
            "message": f"Reloaded {len(games)} games",
            "game_ids": list(games.keys())
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reloading games: {str(e)}")