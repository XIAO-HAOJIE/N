import pygame
import math
import random

# 初始化pygame
pygame.init()

# 屏幕设置
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("浪漫粒子爱心")
clock = pygame.time.Clock()

# 爱心粒子类
class Particle:
    def __init__(self):
        self.theta = random.uniform(0, 2 * math.pi)
        self.radius = random.uniform(0.5, 1.0)
        self.base_color = (255, 105, 180)  # 粉色基色
        self.size = random.uniform(1, 2)
        self.speed = random.uniform(0.01, 0.03)

    def update(self, t):
        # 爱心参数方程 + 动态缩放
        x = 16 * math.sin(self.theta) ** 3
        y = 13 * math.cos(self.theta) - 5 * math.cos(2*self.theta) - 2 * math.cos(3*self.theta) - math.cos(4*self.theta)
        scale = 1 + 0.5 * math.sin(t + self.theta * 2)  # 缩放幅度更大，效果更明显
        x = x * 12 * scale
        y = y * 12 * scale
        # 颜色渐变（边缘更淡）
        distance = math.sqrt(x**2 + y**2)
        max_dist = 12 * 16  # 最大距离（爱心轮廓到中心的距离）
        alpha = max(50, 255 - int(distance / max_dist * 200))
        color = (*self.base_color, alpha)
        return x, y, color

# 生成大量粒子
PARTICLE_COUNT = 5000
particles = [Particle() for _ in range(PARTICLE_COUNT)]

# 主循环
running = True
t = 0
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))  # 黑色背景

    for p in particles:
        x, y, color = p.update(t)
        screen_x = WIDTH // 2 + int(x)
        screen_y = HEIGHT // 2 - int(y)
        if 0 < screen_x < WIDTH and 0 < screen_y < HEIGHT:
            pygame.draw.circle(screen, color, (screen_x, screen_y), int(p.size))

    t += 0.05
    pygame.display.flip()
    clock.tick(60)

pygame.quit()