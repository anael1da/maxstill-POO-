"""
corrida.py — Competição entre Max e Romerito.
"""

from pathlib import Path
import math
import pygame
from config import SW, SH, font_lg, font_md


class Corrida:

    def __init__(self):
        base = Path(__file__).parent

        # CENÁRIO
        caminho = base / "assets" / "pista_corrida.png"
        imagem = pygame.image.load(str(caminho)).convert()
        escala = min(SW / imagem.get_width(), SH / imagem.get_height())
        largura = round(imagem.get_width() * escala)
        altura = round(imagem.get_height() * escala)
        imagem = pygame.transform.smoothscale(imagem, (largura, altura))

        self.background = pygame.Surface((SW, SH))
        self.background.fill((20, 18, 27))
        self.offset_x = (SW - largura) // 2
        self.offset_y = (SH - altura) // 2
        self.background.blit(imagem, (self.offset_x, self.offset_y))

        topo_pista = self.offset_y + round(347 * escala)
        fim_pista = self.offset_y + round(620 * escala)
        self.walls = [
            pygame.Rect(0, 0, SW, topo_pista),
            pygame.Rect(0, fim_pista, SW, SH - fim_pista),
            pygame.Rect(0, 0, 4, SH),
            pygame.Rect(SW - 4, 0, 4, SH),
        ]
        self.player_y = (topo_pista + fim_pista) // 2

        # Sprites de Romerito: parado, correndo, comemorando e triste.
        sheet = pygame.image.load(str(base / "assets" / "romerito.png")).convert_alpha()
        self.idle_sprite = self._sprite(sheet, (270, 195, 122, 365), (48, 70))
        self.run_sprite = self._sprite(sheet, (961, 595, 217, 314), (48, 70))
        self.happy_sprite = self._sprite(sheet, (306, 1619, 163, 203), (62, 76))
        self.sad_sprite = self._sprite(sheet, (531, 1649, 128, 180), (58, 72))

        self.rival_x = 80
        self.rival_y = self.player_y - 35
        self.rival_speed = 2.5
        self.finish_x = SW - 60
        self.done = False
        self.winner = None
        self.started = False
        self.countdown_started_at = None
        self.result_started_at = None
        self.result_pose = None

    @staticmethod
    def _sprite(sheet, rect, size):
        sprite = sheet.subsurface(pygame.Rect(rect)).copy()
        return pygame.transform.smoothscale(sprite, size)

    def begin_countdown(self):
        self.countdown_started_at = pygame.time.get_ticks()

    def countdown_number(self):
        if self.countdown_started_at is None:
            return None
        elapsed = pygame.time.get_ticks() - self.countdown_started_at
        if elapsed < 3000:
            return str(3 - elapsed // 1000)
        if elapsed < 3800:
            return "VAI!"
        self.started = True
        return None

    def update(self, player, keys):
        if self.done or not self.started:
            return

        if keys[pygame.K_SPACE] or keys[pygame.K_d]:
            player.move(1, 0, self.walls)
        else:
            player.stop()

        self.rival_x += self.rival_speed

        if player.x >= self.finish_x:
            self.winner = "max"
            self.done = True
        elif self.rival_x >= self.finish_x:
            self.winner = "romerito"
            self.done = True

    def start_result_animation(self, winner):
        self.result_pose = self.happy_sprite if winner == "max" else self.sad_sprite
        self.result_started_at = pygame.time.get_ticks()

    def result_animation_finished(self):
        return (
            self.result_started_at is not None
            and pygame.time.get_ticks() - self.result_started_at >= 1700
        )

    def draw(self, screen):
        screen.blit(self.background, (0, 0))

        pygame.draw.line(
            screen, (255, 255, 255),
            (self.finish_x, 0), (self.finish_x, SH), 4
        )

        # Durante a preparação Romerito fica parado, esperando o jogador.
        if self.result_pose is not None:
            elapsed = pygame.time.get_ticks() - self.result_started_at
            bounce = round(math.sin(elapsed / 130) * 3)
            sprite = self.result_pose
            x = self.rival_x - sprite.get_width() // 2
            y = self.rival_y - sprite.get_height() + bounce
        else:
            sprite = self.run_sprite if self.started else self.idle_sprite
            x = self.rival_x - sprite.get_width() // 2
            y = self.rival_y - sprite.get_height()

        screen.blit(sprite, (int(x), int(y)))

        # Contagem regressiva só começa depois que o diálogo termina.
        if self.countdown_started_at is not None and not self.started:
            texto = self.countdown_number()
            if texto:
                cor = (255, 220, 80) if texto != "VAI!" else (120, 255, 140)
                imagem = font_lg.render(texto, True, cor)
                screen.blit(imagem, imagem.get_rect(center=(SW // 2, 105)))
                dica = font_md.render("Prepare-se! Use ESPAÇO ou D", True, (255, 255, 255))
                screen.blit(dica, dica.get_rect(center=(SW // 2, 145)))