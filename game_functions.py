import sys
import pygame
from bullet import Bullet
from alien_enemy import Alien

# --- SİLİNEN FONKSİYONLAR ---
# get_number_aliens_x
# get_number_rows
# create_alien
# create_fleet
# check_fleet_edges
# change_fleet_direction
# ---------------------------

def check_events(ai_settings, screen, stats, ship, aliens, bullets):
    """Klavye ve fare olaylarını kontrol et."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            check_keydown_events(event, ai_settings, screen, stats, ship, aliens, bullets)
        elif event.type == pygame.KEYUP:
            check_keyup_events(event, ship)
        # 'P' tuşuna gerek kalmadı, oyun direkt başlasın (veya sen ekleyebilirsin)

def check_keydown_events(event, ai_settings, screen, stats, ship, aliens, bullets):
    """Tuş basımlarını kontrol et."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = True
    elif event.key == pygame.K_LEFT:
        ship.moving_left = True
    elif event.key == pygame.K_SPACE:
        fire_bullet(ai_settings, screen, ship, bullets)
    elif event.key == pygame.K_q:
        pygame.quit()
        sys.exit()

def check_keyup_events(event, ship):
    """Tuş bırakmalarını kontrol et."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = False
    elif event.key == pygame.K_LEFT:
        ship.moving_left = False

def fire_bullet(ai_settings, screen, ship, bullets):
    """Mermi ateşleme logic'i."""
    if len(bullets) < ai_settings.bullets_allowed:
        new_bullet = Bullet(ai_settings, screen, ship)
        bullets.add(new_bullet)

def update_screen(ai_settings, screen, stats, ship, aliens, bullets):
    """Ekrandaki resimleri güncelle ve ekranı yenile."""
    screen.fill(ai_settings.bg_color)
    
    for bullet in bullets.sprites():
        bullet.draw_bullet()
    
    aliens.draw(screen) # Sprite Group draw metodu
    
    ship.blitme()
    
    # Skor HUD'u sildim (Rastgele spawn'da can takibi zordur, oyun oynamak içindir)
    # Eğer istersen geri ekleyebilirsin.
    
    pygame.display.flip()

def update_bullets(ai_settings, screen, ship, aliens, bullets):
    """Mermilerin durumunu güncelle ve çarpışmaları kontrol et."""
    bullets.update()
    
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)
            
    # Mermi-Uzaylı çarpışması
    pygame.sprite.groupcollide(bullets, aliens, True, True)
    # Filo reset logic'ini sildik.

def update_aliens(ai_settings, screen, stats, ship, aliens, bullets):
    """Tüm uzaylıları günceller ve çarpışmaları kontrol eder."""
    aliens.update()
    
    # Gemi-Uzaylı çarpışması kontrolü
    if pygame.sprite.spritecollideany(ship, aliens):
        # Basitlik için sadece yazdırıyoruz. Gerçek bir oyunda can azalır.
        print("GEMİ VURULDU!")
        aliens.empty() # Tüm uzaylıları temizle (Reset)
        
    # Uzaylıların yere değmesi kontrolü
    check_aliens_bottom(screen, aliens)

def check_aliens_bottom(screen, aliens):
    """Uzaylıların ekranın altına değip değmediğini kontrol eder."""
    screen_rect = screen.get_rect()
    for alien in aliens.sprites():
        if alien.rect.top >= screen_rect.bottom:
            aliens.remove(alien) # Ekrandan çıkan uzaylıyı sil