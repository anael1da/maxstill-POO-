
"""
utils.py — Funções utilitárias de desenho e texto.

Usadas por praticamente todos os outros módulos para renderizar
texto, retângulos com borda e a HUD do jogo.
"""

import pygame
from config import SW, font_lg, font_md, font_sm
from colors import C_WHITE, C_GRAY, C_ACCENT, C_YELLOW


def draw_rect_border(surf, color, rect, radius=4, border=2):
    """
    Desenha um retângulo colorido com borda mais escura.
    """
    pygame.draw.rect(surf, color, rect, border_radius=radius)

    darker = tuple(max(0, c - 60) for c in color)

    pygame.draw.rect(
        surf,
        darker,
        rect,
        border,
        border_radius=radius
    )


def draw_text_center(surf, text, font, color, cx, cy):
    """
    Renderiza texto centralizado horizontalmente.
    """
    img = font.render(text, True, color)

    surf.blit(
        img,
        (cx - img.get_width() // 2,
         cy - img.get_height() // 2)
    )


def draw_text(surf, text, font, color, x, y):
    """
    Renderiza texto alinhado à esquerda.
    """
    surf.blit(font.render(text, True, color), (x, y))


def wrap_text(text, font, max_width):
    """
    Quebra uma string longa em múltiplas linhas.
    """
    words = text.split()
    lines, line = [], ""

    for w in words:
        test = (line + " " + w).strip()

        if font.size(test)[0] <= max_width:
            line = test
        else:
            if line:
                lines.append(line)

            line = w

    if line:
        lines.append(line)

    return lines


# ─────────────────────────────────────────────────────
# HUD SUPERIOR DO JOGO
# ─────────────────────────────────────────────────────

def draw_hud(surf, player, phase_label):
    """
    Desenha dois pequenos painéis nos cantos superiores
    da tela, deixando o centro do cenário livre.
    """

    # ─────────────────────────────────────────────
    # PAINEL ESQUERDO: NOME DO JOGO E INSTRUÇÕES
    # ─────────────────────────────────────────────

    left_width = 370
    left_height = 42

    left_panel = pygame.Surface(
        (left_width, left_height),
        pygame.SRCALPHA
    )

    left_panel.fill((5, 3, 15, 190))

    surf.blit(left_panel, (5, 5))

    pygame.draw.rect(
        surf,
        C_ACCENT,
        (5, 5, left_width, left_height),
        1
    )

    draw_text(
        surf,
        "EU SEI O QUE VOCÊS FIZERAM",
        font_sm,
        C_ACCENT,
        12,
        7
    )

    # Instruções da fase
    phase_img = font_sm.render(
        phase_label,
        True,
        C_WHITE
    )

    max_width = left_width - 20

    if phase_img.get_width() > max_width:
        phase_img = pygame.transform.scale(
            phase_img,
            (max_width, phase_img.get_height())
        )

    surf.blit(phase_img, (12, 26))

    # ─────────────────────────────────────────────
    # PAINEL DIREITO: PISTAS E PONTUAÇÃO
    # ─────────────────────────────────────────────

    pts_txt = (
        f"Pistas: {len(player.pistas)}/4   "
        f"Pontos: {player.score}"
    )

    pts_img = font_sm.render(
        pts_txt,
        True,
        C_YELLOW
    )

    panel_width = pts_img.get_width() + 20
    panel_height = 30

    panel_x = SW - panel_width - 5
    panel_y = 5

    right_panel = pygame.Surface(
        (panel_width, panel_height),
        pygame.SRCALPHA
    )

    right_panel.fill((5, 3, 15, 190))

    surf.blit(right_panel, (panel_x, panel_y))

    pygame.draw.rect(
        surf,
        C_ACCENT,
        (panel_x, panel_y, panel_width, panel_height),
        1
    )

    surf.blit(
        pts_img,
        (panel_x + 10, panel_y + 6)
    )
