import pygame

class Settings:
    """Oyunun tüm ayarlarını saklayan sınıf."""

    def __init__(self):
        # Ekran ayarları
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (230, 230, 230)

        # Gemi ayarları
        self.ship_limit = 3

        # Mermi ayarları
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # --- YENİ RASTGELE AYARLAR ---
        self.ship_speed = 3.0
        self.bullet_speed_factor = 4.0
        
        # Uzaylıların düşme hızı (Rastgelelik Alien sınıfında eklenecek)
        self.alien_speed_min = 0.5
        self.alien_speed_max = 2.0
        
        # Saniyede kaç uzaylı spawn olsun? (Örn: 1.5 saniyede bir)
        self.alien_spawn_rate_ms = 1500