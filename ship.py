import pygame

class Ship:
    """Gemi ve geminin hareketlerini yöneten sınıf."""

    def __init__(self, ai_settings, screen):
        self.screen = screen
        self.ai_settings = ai_settings

        # Gemiyi yükle ve ölçeklendir (Çok büyük olmaması için)
        original_image = pygame.image.load("ship.bmp")
        
        # 1. ADIM: Saydamlık Ekle. Beyaz arka planı yok eder (Colorkey).
        # Eğer resmin arka planı siyahsa (0,0,0) kullan.
        original_image.set_colorkey((255, 255, 255)) 
        
        # 2. ADIM: Resmi makul bir boyuta küçült (Örn: 50x50 piksel).
        self.image = pygame.transform.scale(original_image, (50, 50))

        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        # Gemiyi ekranın alt merkezine yerleştir
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom - 10

        self.center = float(self.rect.centerx)

        # Hareket bayrakları
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Geminin pozisyonunu güncelle."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.ship_speed

        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.ship_speed

        self.rect.centerx = self.center

    def center_ship(self):
        """Gemiyi ekranın alt-merkezine sıfırlar."""
        self.rect.centerx = self.screen_rect.centerx
        self.center = float(self.rect.centerx)

    def blitme(self):
        """Gemiyi ekranda çiz."""
        self.screen.blit(self.image, self.rect)