class GameStats:
    """Uzaylı Vurma Oyunu için istatistikleri takip eder."""

    def __init__(self, ai_settings):
        self.ai_settings = ai_settings
        self.reset_stats()
        # Oyunu aktif olmayan bir durumda başlatır.
        self.game_active = False

    def reset_stats(self):
        """Oyun sırasında değişebilecek istatistikleri sıfırlar."""
        self.ships_left = self.ai_settings.ship_limit