import cv2
import numpy as np
import random
from src.player import Player
from src.track import TrackManager
from src.objects import Wall, Booster, MovingWall
from src.audio import AudioManager

mouse_x, mouse_y = 0, 0

def mouse_callback(event, x, y, flags, param):
    global mouse_x, mouse_y
    mouse_x, mouse_y = x, y

def main():
    width, height = 800, 600
    window_name = "PyTorch Racer"
    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, mouse_callback)

    player = Player(width, height)
    track_manager = TrackManager(width, height)
    audio_manager = AudioManager()

    game_objects = []
    object_spawn_timer = 0

    game_over = False

    while not game_over:
        frame = np.zeros((height, width, 3), dtype=np.uint8)

        track_manager.update()
        track_manager.draw(frame)

        player.update(mouse_x, mouse_y)
        player.draw(frame)

        # Check for track collision
        if track_manager.is_off_track(player):
            audio_manager.play_sound('collision')
            game_over = True

        # Spawn new objects
        object_spawn_timer += 1
        if object_spawn_timer > 50: # spawn every 50 frames
            object_spawn_timer = 0

            spawn_y = -20
            left_bound, right_bound = track_manager.get_track_bounds_at(spawn_y)

            if left_bound is not None:
                spawn_x = random.uniform(left_bound, right_bound)
                rand_val = random.random()
                if rand_val < 0.5:
                    game_objects.append(Wall(spawn_x, spawn_y))
                elif rand_val < 0.8:
                    game_objects.append(MovingWall(spawn_x, spawn_y))
                else:
                    game_objects.append(Booster(spawn_x, spawn_y))

        # Update and draw objects, and check for collisions
        for obj in list(game_objects):
            obj.update(track_manager.speed)
            obj.draw(frame)

            if obj.collides_with(player):
                if isinstance(obj, Wall) or isinstance(obj, MovingWall):
                    audio_manager.play_sound('collision')
                    game_over = True
                elif isinstance(obj, Booster):
                    audio_manager.play_sound('booster')
                    track_manager.speed += 2 # Speed up
                    game_objects.remove(obj)

            # Remove objects that are off-screen
            if obj.position[1] > height + obj.size:
                game_objects.remove(obj)

        cv2.imshow(window_name, frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break

    # Game Over screen
    if game_over:
        font = cv2.FONT_HERSHEY_SIMPLEX
        text = "Game Over"
        text_size = cv2.getTextSize(text, font, 2, 3)[0]
        text_x = (width - text_size[0]) // 2
        text_y = (height + text_size[1]) // 2
        cv2.putText(frame, text, (text_x, text_y), font, 2, (255, 255, 255), 3)
        cv2.imshow(window_name, frame)
        cv2.waitKey(0)


    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
