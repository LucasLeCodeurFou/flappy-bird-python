import pygame
import random
import sys

# Screen dimensions
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600

# Game settings
GRAVITY = 0.5
JUMP_STRENGTH = -10
PIPE_GAP = 150
PIPE_SPEED = 3
PIPE_FREQUENCY = 1500  # milliseconds between pipes

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)

class Bird:
    def __init__(self):
        self.x = 50
        self.y = SCREEN_HEIGHT // 2
        self.velocity = 0
        self.width = 34
        self.height = 24

    def flap(self):
        self.velocity = JUMP_STRENGTH

    def update(self):
        self.velocity += GRAVITY
        self.y += self.velocity

    def get_rect(self):
        return pygame.Rect(self.x, int(self.y), self.width, self.height)

class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = 52
        # Determine heights of top and bottom pipes
        gap_y = random.randint(100, SCREEN_HEIGHT - 100 - PIPE_GAP)
        self.top = pygame.Rect(self.x, 0, self.width, gap_y)
        self.bottom = pygame.Rect(self.x, gap_y + PIPE_GAP, self.width, SCREEN_HEIGHT - (gap_y + PIPE_GAP))

    def update(self):
        self.x -= PIPE_SPEED
        self.top.x = self.x
        self.bottom.x = self.x

    def is_offscreen(self):
        return self.x + self.width < 0

    def get_top_rect(self):
        return self.top

    def get_bottom_rect(self):
        return self.bottom

class FlappyBirdGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Flappy Bird")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)
        self.reset_game()

    def reset_game(self):
        self.bird = Bird()
        self.pipes = []
        self.score = 0
        self.last_pipe_time = pygame.time.get_ticks()
        self.game_over = False

    def spawn_pipe(self):
        pipe = Pipe(SCREEN_WIDTH)
        self.pipes.append(pipe)

    def check_collisions(self):
        bird_rect = self.bird.get_rect()
        # Check screen boundaries
        if bird_rect.top <= 0 or bird_rect.bottom >= SCREEN_HEIGHT:
            return True
        # Check pipe collisions
        for pipe in self.pipes:
            if bird_rect.colliderect(pipe.get_top_rect()) or bird_rect.colliderect(pipe.get_bottom_rect()):
                return True
        return False

    def update_score(self):
        for pipe in self.pipes:
            # Increase score when bird passes a pipe
            if pipe.x + pipe.width < self.bird.x and not hasattr(pipe, 'scored'):
                self.score += 1
                pipe.scored = True

    def run(self):
        running = True
        while running:
            self.clock.tick(60)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE and not self.game_over:
                        self.bird.flap()
                    if event.key == pygame.K_r and self.game_over:
                        self.reset_game()
            if not self.game_over:
                # Spawn pipes periodically
                current_time = pygame.time.get_ticks()
                if current_time - self.last_pipe_time > PIPE_FREQUENCY:
                    self.spawn_pipe()
                    self.last_pipe_time = current_time
                # Update bird
                self.bird.update()
                # Update pipes
                for pipe in list(self.pipes):
                    pipe.update()
                    if pipe.is_offscreen():
                        self.pipes.remove(pipe)
                # Check collisions
                if self.check_collisions():
                    self.game_over = True
                # Update score
                self.update_score()
            # Draw everything
            self.draw()
        pygame.quit()
        sys.exit()

    def draw(self):
        self.screen.fill(BLUE)
        # Draw bird
        bird_rect = self.bird.get_rect()
        pygame.draw.rect(self.screen, BLACK, bird_rect)
        # Draw pipes
        for pipe in self.pipes:
            pygame.draw.rect(self.screen, GREEN, pipe.get_top_rect())
            pygame.draw.rect(self.screen, GREEN, pipe.get_bottom_rect())
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        self.screen.blit(score_text, (10, 10))
        if self.game_over:
            game_over_text = self.font.render("Game Over! Press R to restart", True, BLACK)
            self.screen.blit(game_over_text, ((SCREEN_WIDTH - game_over_text.get_width()) // 2, SCREEN_HEIGHT // 2))
        pygame.display.flip()

if __name__ == "__main__":
    game = FlappyBirdGame()
    game.run()
