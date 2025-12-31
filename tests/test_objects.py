import pytest
import torch
from src.objects import Wall, Booster, MovingWall
from src.player import Player

def test_object_creation():
    wall = Wall(100, 100)
    booster = Booster(200, 200)
    moving_wall = MovingWall(300, 300)
    assert wall is not None
    assert booster is not None
    assert moving_wall is not None

def test_moving_wall_movement_clamp():
    moving_wall = MovingWall(100, 100, speed_x=5, range_x=20)
    initial_x = moving_wall.position[0]

    # Move the wall to the right edge
    for _ in range(4): # 100 -> 105 -> 110 -> 115 -> 120
        moving_wall.update(0)
    assert moving_wall.position[0] == initial_x + 20
    assert moving_wall.speed_x == -5

    # Move to the left edge
    for _ in range(8): # 120 -> ... -> 80
        moving_wall.update(0)
    assert moving_wall.position[0] == initial_x - 20
    assert moving_wall.speed_x == 5

def test_wall_bounding_box_collision():
    wall = Wall(100, 100, size=20)
    player = Player(800, 600)

    # Player's y is 550 by default, move it for the test
    player.y_pos = 100.0

    # Test collision inside from the right
    player.x_pos = torch.tensor([119.0])
    assert wall.collides_with(player)

    # Test no collision outside from the right
    player.x_pos = torch.tensor([121.0])
    assert not wall.collides_with(player)

    # Test collision inside from the left
    player.x_pos = torch.tensor([81.0])
    assert wall.collides_with(player)

    # Test no collision outside from the left
    player.x_pos = torch.tensor([79.0])
    assert not wall.collides_with(player)
