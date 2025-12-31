import numpy as np
import cv2
import random

class TrackManager:
    def __init__(self, width, height, track_width=250, speed=5):
        self.width = width
        self.height = height
        self.track_width = track_width
        self.speed = speed
        self.segments = []

        # Sine wave parameters for track curvature
        self.wave_amplitude = 150
        self.wave_frequency = 0.005
        self.wave_phase = 0

        self._initialize_track()
        self.difficulty_timer = 0
        self.speed_increase_interval = 300
        self.speed_increase_amount = 0.5

    def _initialize_track(self):
        for y in range(self.height, -self.height, -50):
            self._generate_new_segment(y)

    def _generate_new_segment(self, y_pos):
        center_x = self.width / 2 + self.wave_amplitude * np.sin(self.wave_frequency * y_pos + self.wave_phase)
        left_bound = center_x - self.track_width / 2
        right_bound = center_x + self.track_width / 2
        self.segments.append({
            'y': y_pos,
            'left': left_bound,
            'right': right_bound,
            'color': (200, 200, 200)
        })

    def update(self):
        self.difficulty_timer += 1
        if self.difficulty_timer > self.speed_increase_interval:
            self.difficulty_timer = 0
            self.speed += self.speed_increase_amount

        self.wave_phase += self.speed * self.wave_frequency
        for segment in self.segments:
            segment['y'] += self.speed

        self.segments = [s for s in self.segments if s['y'] < self.height + 50]

        if self.segments:
            last_y = self.segments[-1]['y']
            if last_y > -50:
                self._generate_new_segment(last_y - 50)

    def draw(self, frame):
        for segment in self.segments:
            y1 = int(segment['y'])
            y2 = int(segment['y'] + 50)
            cv2.rectangle(frame, (int(segment['left']), y1), (int(segment['right']), y2), segment['color'], -1)
            stripe_width = 10
            stripe_height = 25
            center_x = int((segment['left'] + segment['right']) / 2)
            if int(segment['y'] / 50) % 2 == 0:
                cv2.rectangle(frame, (center_x - stripe_width // 2, y1), (center_x + stripe_width // 2, y1 + stripe_height), (255, 255, 255), -1)

    def is_off_track(self, player):
        player_x = player.position[0].item()
        player_y = player.position[1].item()

        for segment in self.segments:
            if segment['y'] <= player_y < segment['y'] + 50:
                if not (segment['left'] < player_x < segment['right']):
                    return True
        return False

    def get_track_bounds_at(self, y_coord):
        for segment in self.segments:
            if segment['y'] <= y_coord < segment['y'] + 50:
                return segment['left'], segment['right']
        return None, None
