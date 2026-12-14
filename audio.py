
import pygame
import os

# Inicializa o sistema de áudio
pygame.mixer.init()

# Pasta onde ficam as músicas
PASTA_AUDIO = os.path.join("assets", "audio")

# Músicas do jogo
MUSICAS = {
    "menu": "menu.mp3",
    "escola": "escola.mp3",
    "minigame": "minigame.mp3",
    "corrida": "corrida.mp3",
    "final": "final.mp3"
}


def tocar_musica(nome, volume=0.5):
    """Toca uma música de acordo com a cena."""
    arquivo = MUSICAS.get(nome)

    if arquivo is None:
        print(f"Música '{nome}' não encontrada.")
        return

    caminho = os.path.join(PASTA_AUDIO, arquivo)

    if not os.path.exists(caminho):
        print(f"Arquivo de música não encontrado: {caminho}")
        return

    try:
        pygame.mixer.music.load(caminho)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)
    except pygame.error as erro:
        print(f"Erro ao tocar música: {erro}")


def parar_musica():
    pygame.mixer.music.stop()


def pausar_musica():
    pygame.mixer.music.pause()


def continuar_musica():
    pygame.mixer.music.unpause()
