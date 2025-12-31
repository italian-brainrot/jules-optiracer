import numpy as np
import cv2

class GameObject:
    def __init__(self, x, y, size):
        self.position = np.array([x, y], dtype=np.float32)
        self.size = size

    def update(self, speed):
        self.position[1] += speed

    def draw(self, frame):
        pass

    def collides_with(self, player):
        player_pos = np.array([player.position[0].item(), player.position[1].item()])
        distance = np.linalg.norm(self.position - player_pos)
        return distance < self.size + player.size

class Wall(GameObject):
    def __init__(self, x, y, size=20):
        super().__init__(x, y, size)
        self.color = (0, 0, 255)

    def draw(self, frame):
        x, y = int(self.position[0]), int(self.position[1])
        cv2.rectangle(frame, (x - self.size, y - self.size), (x + self.size, y + self.size), self.color, -1)

    def collides_with(self, player):
        player_x = player.position[0].item()
        player_y = player.position[1].item()

        # Bounding box collision
        return (self.position[0] - self.size < player_x < self.position[0] + self.size and
                self.position[1] - self.size < player_y < self.position[1] + self.size)

class MovingWall(Wall):
    def __init__(self, x, y, size=20, speed_x=3, range_x=50):
        super().__init__(x, y, size)
        self.initial_x = x
        self.speed_x = speed_x
        self.range_x = range_x

    def update(self, speed):
        super().update(speed)
        self.position[0] += self.speed_x
        if self.position[0] >= self.initial_x + self.range_x:
            self.position[0] = self.initial_x + self.range_x
            self.speed_x *= -1
        elif self.position[0] <= self.initial_x - self.range_x:
            self.position[0] = self.initial_x - self.range_x
            self.speed_x *= -1

class Booster(GameObject):
    def __init__(self, x, y, size=15):
        super().__init__(x, y, size)
        self.color = (255, 255, 0)

    def draw(self, frame):
        x, y = int(self.position[0]), int(self.position[1])
        pts = np.array([[x, y - self.size], [x - self.size, y + self.size], [x + self.size, y + self.size]], np.int32)
        pts = pts.reshape((-1, 1, 2))
        cv2.fillPoly(frame, [pts], self.color)
