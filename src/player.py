import torch
import cv2

class Player:
    def __init__(self, width, height, optimizer_class=torch.optim.Adam, lr=0.1):
        self.y_pos = height - 50.0
        self.x_pos = torch.tensor([width / 2.0], requires_grad=True)
        self.optimizer = optimizer_class([self.x_pos], lr=lr)
        self.size = 15

    def _loss_fn(self, mouse_x):
        target_x = torch.tensor([float(mouse_x)])
        return torch.nn.functional.mse_loss(self.x_pos, target_x)

    def update(self, mouse_x, mouse_y):
        def closure():
            self.optimizer.zero_grad()
            loss = self._loss_fn(mouse_x)
            loss.backward()
            return loss

        self.optimizer.step(closure)

    def draw(self, frame):
        pos_x = int(self.x_pos.item())
        pos_y = int(self.y_pos)
        cv2.circle(frame, (pos_x, pos_y), self.size, (0, 255, 0), -1)

    @property
    def position(self):
        return torch.tensor([self.x_pos.item(), self.y_pos])
