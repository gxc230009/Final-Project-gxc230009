import word_bank
import random
import pygame

class FallingWord():
    def __init__(self, word, screen_res):
         self.word = word
         self.x = random.randrange(0, screen_res[0] - 100)
         self.y = random.randrange(-500, 0)
         self.speed = random.randrange(100, 200)
         self.font = pygame.font.Font(None, 32)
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
        box = pygame.Rect(40, 640, 1053, 55)
        pygame.draw.rect(surface, (255, 255, 255), box, 2)
        font = pygame.font.Font(None, 28)
        text = font.render(", ".join(self.collected_words), True, (255, 255, 255))
        surface.blit(text, (50, 655))

def choose_word_count(screen, category, image_file):
     font = pygame.font.Font(None, 48)
     buttons = []
     image = pygame.image.load(image_file)
     image = pygame.transform.scale(image, (230, 190))
     for i in range (1,4):
          rect = pygame.Rect(270 +((i - 1) * 175), 480, 150, 80)
          buttons.append((rect, i))
          
     while True:
        screen.fill((198, 158, 255))
        title = font.render(category, True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(566, 80)))
        prompt = font.render("How many words?", True, (255, 255, 255))
        screen.blit(prompt, prompt.get_rect(center=(566, 160)))
        image_rect = image.get_rect(center=(566, 320))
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
     font = pygame.font.Font(None, 80)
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
          rect = text.get_rect(center=(566, 363))
          screen.blit(text, rect)
          pygame.display.flip()
     return True

def show_results(screen, results):
     font = pygame.font.Font(None, 48)
     small_font = pygame.font.Font(None, 34)
     image = pygame.image.load("Persona.PNG")
     image = pygame.transform.scale(image, (350, 350))

     while True:
          screen.fill((198, 158, 255))
          title = font.render("What to draw", True, (255, 255, 255))
          screen.blit(title, title.get_rect(center=(566, 65)))
          image_rect = image.get_rect(bottomright=(1118, 710))
          screen.blit(image, image_rect)
          y = 150
          for category, words in results:
               heading = font.render(category, True, (45, 18, 85))
               screen.blit(heading, (450, y))
               word_text = small_font.render(", ".join(words), True, (255, 255, 255))
               screen.blit(word_text, (450, y + 45))
               y += 110
          message = small_font.render("Close window to quit.", True, (255, 255, 255))
          screen.blit(message, (450, 680))
          pygame.display.flip()
          for event in pygame.event.get():
               if event.type == pygame.QUIT:
                    return

def start_screen(screen):
     font = pygame.font.Font(None, 75)
     button_font = pygame.font.Font(None, 42)
     button = pygame.Rect(180, 470, 230, 75)
     image = pygame.image.load("Persona.PNG")
     image = pygame.transform.scale(image, (400, 400))
     while True:
          screen.fill((198, 158, 255))
          title = font.render("Brainstorm: ", True, (255, 255, 255))
          subtitle = button_font.render("Cure for art block", True, (255, 255, 255))
          screen.blit(title, title.get_rect(center=(300, 230)))
          screen.blit(subtitle, subtitle.get_rect(center=(300, 300)))
          image_rect = image.get_rect(bottomright=(1115, 710))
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
    bucket = pygame.transform.scale(bucket, (90, 90))
    pygame.display.set_caption("Digital Rain")
    clock = pygame.time.Clock()
    resolution = (1133, 726)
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