import pytest
import torch
from src.player import Player

def test_player_creation():
    player = Player(800, 600)
    assert player is not None
    assert player.position.shape == (2,)

def test_player_horizontal_movement():
    player = Player(800, 600)
    initial_position = player.position.clone()

    # Simulate a mouse position
    mouse_x, mouse_y = 200, 300 # Y coordinate is irrelevant now

    # Update the player's position
    player.update(mouse_x, mouse_y)

    # Check that the player's X position has changed
    assert player.position[0] != initial_position[0]

    # Check that the player's Y position has NOT changed
    assert player.position[1] == initial_position[1]

    # Check that the player is moving towards the mouse's X position
    initial_distance_x = abs(initial_position[0].item() - mouse_x)
    new_distance_x = abs(player.position[0].item() - mouse_x)

    assert new_distance_x < initial_distance_x
