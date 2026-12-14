
"""
=======================================================
  EU SEI O QUE VOCÊS FIZERAM NA CORRIDA PASSADA
=======================================================
  CONTROLES:
    W A S D   - Movimentação
    E / Espaço - Interagir com NPCs
    ESC       - Pausar / Sair
=======================================================
 
  ESTRUTURA GERAL DO PROJETO (dividida em módulos):
    config.py    → constantes globais, mapa (RAW_MAP) e fontes
    colors.py    → paleta de cores
    utils.py     → funções utilitárias de desenho/texto e HUD
    dialog.py    → DialogBox (caixa de diálogo)
    player.py    → Player (personagem controlável)
    npc.py       → NPC_DATA (falas/pistas) e classe NPC
    map.py       → GameMap (mapa e colisão com paredes)
    minigames/   → base.py + piscina.py + gol.py + peruca.py + fios.py
    screens.py   → telas de título, pausa, pistas e fim de jogo
    game.py      → Game (gerenciador de estado principal)
    main.py      → main() – loop principal do jogo (este arquivo)
=======================================================
"""

import sys
import pygame

from config import SW, SH
from screens import screen_title, screen_pause
from game import Game
from audio import tocar_musica


def main():
    """
    Ponto de entrada do programa. Inicializa a janela e executa o loop externo.
    """

    screen = pygame.display.set_mode((SW, SH))
    pygame.display.set_caption("Eu Sei o Que Vocês Fizeram na Corrida Passada")
    clock = pygame.time.Clock()

    while True:
        # Toca a música do menu
        tocar_musica("menu")

        # Exibe título e aguarda ENTER
        screen_title(screen, clock)

        # Cria uma nova sessão de jogo
        game = Game(screen, clock)

        running = True
        while running:
            clock.tick(60)

            events = []
            for ev in pygame.event.get():
                if ev.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
                    # Pausa o jogo
                    result = screen_pause(screen, clock)

                    if result != "resume":
                        running = False
                else:
                    events.append(ev)

            if not running:
                break

            game.update(events)
            game.draw()


# PONTO DE ENTRADA
if __name__ == "__main__":
    main()
