import pygame
from pygame.sprite import Group

from settings import Settings
from game_stats import GameStats # Artık çok gerekli değil ama dursun
from ship import Ship
from alien_enemy import Alien # Yeni Alien'ı import et
import game_functions as gf

def run_game():
    """Oyunun ana döngüsünü başlat."""
    pygame.init()
    
    ai_settings = Settings()
    
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )
    pygame.display.set_caption("Rastgele Uzaylı Vurma")
    
    stats = GameStats(ai_settings)
    
    ship = Ship(ai_settings, screen)
    bullets = Group()
    aliens = Group()
    
    # Saati oluştur
    clock = pygame.time.Clock()
    
    # --- SPAWN ZAMANLAYICISI ---
    # Pygame'e her X milisaniyede bir USEREVENT tetiklemesini söyle.
    ALIEN_SPAWN_EVENT = pygame.USEREVENT + 1
    pygame.time.set_timer(ALIEN_SPAWN_EVENT, ai_settings.alien_spawn_rate_ms)
    
    # Basitlik için oyun direkt aktif başlasın.
    stats.game_active = True 
    pygame.mouse.set_visible(False)
    
    while True:
        # 1. ADIM: Olay Döngüsünü Manuel Olarak Kontrol Et
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # --- YENİ UZAYLI SPAWN OLAYI ---
            elif event.type == ALIEN_SPAWN_EVENT and stats.game_active:
                new_alien = Alien(ai_settings, screen)
                aliens.add(new_alien)
                
            # Diğer olayları (Klavye) game_functions'a gönder (Hafifçe değiştirdik)
            gf.check_keydown_events_main(event, ai_settings, screen, stats, ship, aliens, bullets)
            gf.check_keyup_events_main(event, ship)
        
        if stats.game_active:
            ship.update()
            gf.update_bullets(ai_settings, screen, ship, aliens, bullets)
            gf.update_aliens(ai_settings, screen, stats, ship, aliens, bullets)
        
        gf.update_screen(ai_settings, screen, stats, ship, aliens, bullets)
        
        clock.tick(60)

# Game_functions'daki klavye fonksiyonlarını main'den çağırmak için ufak wrapperlar ekledim:
# (Alternatif olarak game_functions'ı tamamen main'e alabilirdik, bu daha temiz)

def check_keydown_events_main(event, ai_settings, screen, stats, ship, aliens, bullets):
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RIGHT:
            ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            gf.fire_bullet(ai_settings, screen, ship, bullets)
        elif event.key == pygame.K_q:
            pygame.quit()
            sys.exit()

def check_keyup_events_main(event, ship):
    if event.type == pygame.KEYUP:
        if event.key == pygame.K_RIGHT:
            ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            ship.moving_left = False

# main.py'ın sonuna bu wrapperları ve ana çağrıyı ekle
gf.check_keydown_events_main = check_keydown_events_main
gf.check_keyup_events_main = check_keyup_events_main

run_game()