import pytest
import torch
from src.track import TrackManager
from src.player import Player

def test_track_collision():
    track_manager = TrackManager(800, 600)
    player = Player(800, 600)

    # Find the track segment where the player is located
    player_y = player.position[1].item()
    current_segment = None
    for segment in track_manager.segments:
        if segment['y'] <= player_y < segment['y'] + 50:
            current_segment = segment
            break

    assert current_segment is not None

    # Test a point inside the track
    player.x_pos = torch.tensor([current_segment['left'] + 10])
    assert not track_manager.is_off_track(player)

    # Test a point outside the track (left)
    player.x_pos = torch.tensor([current_segment['left'] - 10])
    assert track_manager.is_off_track(player)

    # Test a point outside the track (right)
    player.x_pos = torch.tensor([current_segment['right'] + 10])
    assert track_manager.is_off_track(player)
