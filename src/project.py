import word_bank
import random
import pygame

class FallingWord():
    def __init__(self, word, screen_res):
         self.word = word
         self.x = random.randrange(0, screen_res[0] - 100)
         self.y = random.randrange(-500, 0)
         self.speed = random.randrange(100, 200)
         self.font = pygame.font.Font(None, 40)
         self.surface = self.font.render(word, True, (255, 255, 255))
         self.rect = self.surface.get_rect(topleft=(self.x, self.y))

    def update(self, dt):
        self.y += self.speed * dt / 1000
        self.rect.topleft = (self.x, self.y)

    def draw(self, surface):
        surface.blit(self.surface, self.rect)
       
     
class Rain():

    def __init__(self, screen_res, word_goal, word_list):
        self.screen_res = screen_res
        self.words = []
        self.word_list = word_list
        self.collected_words = []
        self.word_goal = word_goal

        for count in range(20):
             self._birth_new_word()

    def update(self, dt, bucket_rect):
            if len(self.collected_words) >= self.word_goal:
                 return
            for word in self.words:
                word.update(dt)
            for word in self.words[:]:
                 if bucket_rect.colliderect(word.rect):
                      self.collected_words.append(word.word)
                      self.words.remove(word)   
                      break
            if len(self.collected_words) >= self.word_goal:
                 self.words = []
                 return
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
        box = pygame.Rect(50, 800, 1440, 70)
        pygame.draw.rect(surface, (255, 255, 255), box, 2)
        font = pygame.font.Font(None, 35)
        text = font.render(", ".join(self.collected_words), True, (255, 255, 255))
        surface.blit(text, (60, 820))

def choose_word_count(screen, category, image_file):
     font = pygame.font.Font(None, 65)
     buttons = []
     image = pygame.image.load(image_file)
     image = pygame.transform.scale(image, (300, 250))
     for i in range (1,4):
          rect = pygame.Rect(415 +((i - 1) * 280), 600, 150, 100)
          buttons.append((rect, i))
          
     while True:
        screen.fill((198, 158, 255))
        title = font.render(category, True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(770, 100)))
        prompt = font.render("How many words?", True, (255, 255, 255))
        screen.blit(prompt, prompt.get_rect(center=(770, 200)))
        image_rect = image.get_rect(center=(770, 400))
        screen.blit(image, image_rect)

        for rect, number in buttons:
          pygame.draw.rect(screen, (45, 18, 85), rect)
          text = font.render(f"{number} ", True, (255, 255, 255))
          screen.blit(text, text.get_rect(center=rect.center))
        pygame.display.flip()
        for event in pygame.event.get():
             if event.type == pygame.QUIT:
                  pygame.quit()
                  return 0
             if event.type == pygame.MOUSEBUTTONDOWN:
                  for rect, number in buttons:
                       if rect.collidepoint(event.pos):
                            return number
        
def run_round(screen, clock, resolution, bucket, word_goal, word_list):
     rain = Rain(resolution, word_goal, word_list)

     while len(rain.collected_words) < word_goal:
          dt = clock.tick(24)

          for event in pygame.event.get():
               if event.type == pygame.QUIT:
                    return None   
          mouse_x, mouse_y = pygame.mouse.get_pos()
          bucket_rect = bucket.get_rect(topleft=(mouse_x, mouse_y))
          rain.update(dt, bucket_rect)
          screen.fill((198, 158, 255))
          rain.draw(screen)
          screen.blit(bucket, (mouse_x, mouse_y))
          pygame.display.flip()
     return rain.collected_words

def transitions(screen, clock, title):
     font = pygame.font.Font(None, 100)
     text = font.render(title, True, (255, 255, 255))
     time_passed = 0
     while time_passed < 1000:
          dt = clock.tick(24)
          time_passed += dt
          for event in pygame.event.get():
               if event.type == pygame.QUIT:
                    return False
          screen.fill((198, 158, 255))
          text.set_alpha(min(255, int(time_passed / 1000 * 255)))
          rect = text.get_rect(center=(770, 454))
          screen.blit(text, rect)
          pygame.display.flip()
     return True

def show_results(screen, results):
     font = pygame.font.Font(None, 65)
     small_font = pygame.font.Font(None, 45)
     image = pygame.image.load("Persona.PNG")
     image = pygame.transform.scale(image, (500, 500))

     while True:
          screen.fill((198, 158, 255))
          title = font.render("What to draw", True, (255, 255, 255))
          screen.blit(title, (1000, 80))
          image_rect = image.get_rect(bottomleft=(20, 890))
          screen.blit(image, image_rect)
          y = 200
          for category, words in results:
               heading = font.render(category, True, (45, 18, 85))
               screen.blit(heading, (600, y))
               word_text = small_font.render(", ".join(words), True, (255, 255, 255))
               screen.blit(word_text, (600, y + 65))
               y += 140
          message = small_font.render("Close window to quit.", True, (255, 255, 255))
          screen.blit(message, (280, 550))
          pygame.display.flip()
          for event in pygame.event.get():
               if event.type == pygame.QUIT:
                    return

def start_screen(screen):
     font = pygame.font.Font(None, 100)
     button_font = pygame.font.Font(None, 55)
     button = pygame.Rect(250, 600, 300, 100)
     image = pygame.image.load("Persona.PNG")
     image = pygame.transform.scale(image, (550, 550))
     while True:
          screen.fill((198, 158, 255))
          title = font.render("Brainstorm: ", True, (255, 255, 255))
          subtitle = button_font.render("Cure for art block", True, (255, 255, 255))
          screen.blit(title, title.get_rect(center=(400, 300)))
          screen.blit(subtitle, subtitle.get_rect(center=(200, 220)))
          image_rect = image.get_rect(bottomleft=(1520, 890))
          screen.blit(image, image_rect)
          pygame.draw.rect(screen, (45, 18, 85), button)
          play_text = button_font.render("PLAY", True, (255, 255, 255))
          screen.blit(play_text, play_text.get_rect(center=button.center))
          pygame.display.flip()
          for event in pygame.event.get():
               if event.type == pygame.QUIT:
                    return False
               if event.type == pygame.MOUSEBUTTONDOWN:
                    if button.collidepoint(event.pos):
                         return True

def main():
    pygame.init()
    bucket = pygame.image.load("Bucket.png")
    bucket = pygame.transform.scale(bucket, (120, 120))
    pygame.display.set_caption("Digital Rain")
    clock = pygame.time.Clock()
    resolution = (1540, 908)
    screen = pygame.display.set_mode(resolution)   
    pygame.mouse.set_visible(True)
    if not start_screen(screen):
         pygame.quit()
         return 
       
    if not transitions(screen, clock, "Medium"):
             pygame.quit()
             return
    word_goal = choose_word_count(screen, "Medium", "Mediums.PNG")
    if word_goal == 0:
         pygame.quit()
         return
    medium_words = run_round(screen, clock, resolution, bucket, word_goal, word_bank.MEDIUMS)
    if medium_words is None:
        pygame.quit()
        return
    if not transitions(screen, clock, "Colors"):
         pygame.quit()
         return

    word_goal = choose_word_count(screen, "Colors", "Colors.PNG")
    if word_goal == 0:
         pygame.quit()
         return
    color_words = run_round(screen, clock, resolution, bucket, word_goal, word_bank.COLORS)
    if color_words is None:
        pygame.quit()
        return
    if not transitions(screen, clock, "Emotions"):
             pygame.quit()
             return

    word_goal = choose_word_count(screen, "Emotions", "Emotions.PNG")
    if word_goal == 0:
         pygame.quit()
         return
    emotions_words = run_round(screen, clock, resolution, bucket, word_goal, word_bank.EMOTIONS)
    if emotions_words is None:
        pygame.quit()
        return
    if not transitions(screen, clock, "Ideas"):
             pygame.quit()
             return

    word_goal = choose_word_count(screen, "Ideas", "Ideas.PNG")
    if word_goal == 0:
         pygame.quit()
         return
    ideas_words = run_round(screen, clock, resolution, bucket, word_goal, word_bank.IDEAS)
    if ideas_words is None:
        pygame.quit()
        return
    pygame.mouse.set_visible(True)
    results = [("Medium(s): ", medium_words),
               ("Color(s): ", color_words),
               ("Emotion(s): ", emotions_words),
               ("Idea(s): ", ideas_words)]
    show_results(screen, results)
    pygame.quit()

if __name__ == "__main__":
      main()