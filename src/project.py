import word_bank
import random
import pygame

class Particle():
    
    def __init__(self, pos=(0,0), size=15, life=1000):
        self.pos = pos
        self.size = size
        self.color = pygame.Color(0, 255, 0)
        self.age = 0
        self.life = life
        self.dead = False
        self.alpha = 255
        self.surface = self.update_surface()

    def update(self, dt):
            self.age += dt
            if self.age > self.life:
                self.dead = True
            self.alpha = 255 * (1 - (self.age / self.life))
    
    def update_surface(self):
            surf = pygame.Surface((self.size*0.8, self.size*0.8))
            surf.fill(self.color)
            return surf
    
    def draw(self, surface):
            if self.dead:
                return
            self.surface.set_alpha(self.alpha)
            surface.blit(self.surface, self.pos)

class ParticleTrail():

    def __init__(self, pos, size, life):
        self.pos = pos
        self.size = size
        self.life = life
        self.particles = []

    def update(self, dt):
        particle = Particle(self.pos, size=self.size, life=self.life)
        self.particles.insert(0, particle)
        self._update_particles(dt)
        self._update_pos()
        
    def _update_particles(self, dt):
        for idx, particle in enumerate(self.particles):
            particle.update(dt)
            if particle.dead:
                del self.particles[idx]
        
    def _update_pos(self):
                x, y = self.pos
                y += self.size
                self.pos = (x, y)
        
    def draw(self, surface):
        for particle in self.particles:
            particle.draw(surface)

class FallingWord():
    def __init__(self, word, screen_res):
         self.word = word
         self.x = random.randrange(0, screen_res[0] - 100)
         self.y = random.randrange(-500, 0)
         self.speed = random.randrange(100, 200)
         self.font = pygame.font.Font(None, 30)
         self.surface = self.font.render(word, True, (255, 255, 255))
         self.rect = self.surface.get_rect(topleft=(self.x, self.y))

    def update(self, dt):
        self.y += self.speed * dt / 1000
        self.rect.topleft = (self.x, self.y)

    def draw(self, surface):
        surface.blit(self.surface, self.rect)
       
     
class Rain():

    def __init__(self, screen_res):
        self.screen_res = screen_res
        self.words = []
        self.word_list = word_bank.MEDIUMS
        self.collected_words = []

        for count in range(20):
             self._birth_new_word()

    def update(self, dt, bucket_rect):
            for word in self.words:
                word.update(dt)
            for word in self.words[:]:
                 if bucket_rect.colliderect(word.rect) and len(self.collected_words) < 1:
                      self.collected_words.append(word.word)
                      self.words.remove(word)   
                      break
            self.words = [word for word in self.words if word.y < self.screen_res[1]]
            while len(self.words) < 20:
                 self._birth_new_word()

    def _birth_new_word(self):
            word = random.choice(self.word_list)
            falling_word = FallingWord(word, self.screen_res)
            self.words.append(falling_word)

    def draw(self, surface):
        for word in self.words:
            word.draw(surface)
        box = pygame.Rect(50, 500, 700, 50)
        pygame.draw.rect(surface, (255, 255, 255), box, 2)
        font = pygame.font.Font(None, 25)
        text = font.render(", ".join(self.collected_words), True, (255, 255, 255))
        surface.blit(text, (60, 520))

def main():
    pygame.init()
    bucket = pygame.image.load("Bucket.png")
    bucket = pygame.transform.scale(bucket, (90, 90))
    pygame.mouse.set_visible(False)
    pygame.display.set_caption("Digital Rain")
    clock = pygame.time.Clock()
    dt = 0
    resolution = (800, 600)
    screen = pygame.display.set_mode(resolution)       
    rain = Rain(resolution)
    running = True
    while running:
        for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False             
        black = pygame.Color(0, 0, 0)    
        screen.fill(black)
        rain.draw(screen)
        mouse_x, mouse_y = pygame.mouse.get_pos()
        bucket_rect = bucket.get_rect(topleft=(mouse_x, mouse_y))
        rain.update(dt, bucket_rect)
        screen.blit(bucket, (mouse_x, mouse_y))
        pygame.display.flip()
        dt = clock.tick(12)
        
        
    pygame.quit()

if __name__ == "__main__":
      main()