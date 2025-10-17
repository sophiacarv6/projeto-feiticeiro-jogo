import random
import math
import sys

# Inicialização do Pygame
pygame.init()

# Configurações da tela
LARGURA = 1400
ALTURA = 900
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Batalha de Magos Medievais")

# Cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (220, 20, 20)
AZUL = (30, 100, 200)
ROXO = (120, 50, 180)
VERDE = (50, 180, 50)
AMARELO = (255, 215, 0)
CINZA_ESCURO = (60, 60, 60)
MARROM = (139, 69, 19)
MARROM_CLARO = (205, 133, 63)
VERDE_MUSGO = (85, 107, 47)
AZUL_ESCURO = (25, 25, 112)
DOURADO = (255, 215, 0)
PRATA = (192, 192, 192)

# Configurações do jogo
FPS = 60
clock = pygame.time.Clock()

# Fontes
font_titulo = pygame.font.Font(None, 72)
font_normal = pygame.font.Font(None, 36)
font_pequena = pygame.font.Font(None, 28)
font_botao = pygame.font.Font(None, 24)
font_dano = pygame.font.Font(None, 40)

# Estado do jogo
ESTADO_MENU = 0
ESTADO_PRONTO = 1
ESTADO_BATALHA = 2
ESTADO_FIM = 3
estado_atual = ESTADO_MENU


class Botao:
    def __init__(self, x, y, largura, altura, texto, cor_fundo, cor_texto, acao=None):
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = texto
        self.cor_fundo = cor_fundo
        self.cor_texto = cor_texto
        self.cor_hover = tuple(min(255, c + 40) for c in cor_fundo)
        self.acao = acao
        self.hover = False
        self.ativo = True

    def atualizar(self, pos_mouse):
        self.hover = self.rect.collidepoint(pos_mouse) and self.ativo

    def desenhar(self, tela):
        cor = self.cor_hover if self.hover and self.ativo else self.cor_fundo
        if not self.ativo:
            cor = tuple(c // 2 for c in self.cor_fundo)

        pygame.draw.rect(tela, cor, self.rect)
        pygame.draw.rect(tela, BRANCO if self.ativo else CINZA_ESCURO, self.rect, 3)

        if self.hover and self.ativo:
            pygame.draw.rect(tela, DOURADO, self.rect, 2)

        cor_texto = self.cor_texto if self.ativo else CINZA_ESCURO
        texto_surface = font_botao.render(self.texto, True, cor_texto)
        texto_rect = texto_surface.get_rect(center=self.rect.center)
        tela.blit(texto_surface, texto_rect)

    def foi_clicado(self, pos):
        return self.rect.collidepoint(pos) and self.ativo

class BarraVida:
    def __init__(self, x, y, largura, altura, vida_max):
        self.x = x
        self.y = y
        self.largura = largura
        self.altura = altura
        self.vida_max = vida_max
        self.vida_atual = vida_max

    def atualizar(self, vida):
        self.vida_atual = vida

    def desenhar(self, tela, nome):
        pygame.draw.rect(tela, CINZA_ESCURO, (self.x, self.y, self.largura, self.altura))
        vida_percent = max(0, self.vida_atual / self.vida_max)
        largura_vida = self.largura * vida_percent

        if vida_percent > 0.6:
            cor_vida = VERDE
        elif vida_percent > 0.3:
            cor_vida = AMARELO
        else:
            cor_vida = VERMELHO

        pygame.draw.rect(tela, cor_vida, (self.x, self.y, largura_vida, self.altura))
        brilho = pygame.Surface((largura_vida, self.altura // 3))
        brilho.set_alpha(100)
        brilho.fill(BRANCO)
        tela.blit(brilho, (self.x, self.y))
        pygame.draw.rect(tela, DOURADO, (self.x, self.y, self.largura, self.altura), 3)

        texto_nome = font_pequena.render(nome, True, BRANCO)
        tela.blit(texto_nome, (self.x, self.y - 30))

        texto_vida = font_pequena.render(f"{int(self.vida_atual)}/{int(self.vida_max)}", True, BRANCO)
        texto_rect = texto_vida.get_rect(center=(self.x + self.largura // 2, self.y + self.altura // 2))
        tela.blit(texto_vida, texto_rect)