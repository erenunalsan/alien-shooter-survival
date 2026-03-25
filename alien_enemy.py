import pygame
from pygame.sprite import Sprite
import random # Rastgele hareket için gerekli

class Alien(Sprite):
    """Rastgele spawn olan ve hareket eden tek bir uzaylı."""

    def __init__(self, ai_settings, screen):
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        # Uzaylıyı yükle ve ölçeklendir
        original_image = pygame.image.load("alien.bmp")
        # Saydamlık: Beyaz arka planı yok et.
        original_image.set_colorkey((255, 255, 255))
        self.image = pygame.transform.scale(original_image, (40, 40))
        self.rect = self.image.get_rect()

        # --- RASTGELE SPAWN ---
        # X koordinatını ekran genişliğine göre rastgele seç (Kenarlardan 40px bırak)
        self.rect.x = random.randint(40, ai_settings.screen_width - 40)
        # Y koordinatını ekranın hemen dışında başlat (Spawn efekti)
        self.rect.y = -40 

        self.y = float(self.rect.y)
        
        # --- RASTGELE HAREKET ---
        # Aşağı düşme hızı (Ayar aralığında rastgele)
        self.speed_y = random.uniform(ai_settings.alien_speed_min, ai_settings.alien_speed_max)
        
        # Yatay (sağa-sola) yalpalama miktarı (Rastgele)
        # -1.0 (Tam sol) ile 1.0 (Tam sağ) arasında bir hız
        self.speed_x = random.uniform(-1.0, 1.0) 

    def update(self):
        """Uzaylıyı aşağı ve rastgele sağa/sola hareket ettir."""
        # Aşağı hareket
        self.y += self.speed_y
        self.rect.y = self.y
        
        # Yatay hareket (Yalpalama)
        self.rect.x += self.speed_x
        
        # Kenar kontrolü (Ekranda kalmaları için)
        if self.rect.right >= self.screen.get_rect().right or self.rect.left <= 0:
            self.speed_x *= -1 # Yön değiştir

    def draw(self):
        """Uzaylıyı ekranda çiz."""
        self.screen.blit(self.image, self.rect)