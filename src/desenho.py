import math
import random

import pygame

from src.config import (
    LARGURA_TELA,
    ALTURA_TELA,
    FUNDO_TOPO,
    FUNDO_BASE,
    PAINEL,
    PAINEL_CLARO,
    BORDA,
    SOMBRA,
    TEXTO,
    TEXTO_SUAVE,
    DESTAQUE,
    VERDE,
    VERMELHO,
    AMARELO,
    FORCA_COR,
    CORDA_COR,
)

LINHAS_TECLADO = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
FAMILIAS_FONTE = "segoeui,helveticaneue,arial,dejavusans,liberationsans"


def criar_fontes():
    def fonte(tamanho, negrito=False):
        return pygame.font.SysFont(FAMILIAS_FONTE, tamanho, bold=negrito)

    return {
        "logo": fonte(58, True),
        "titulo": fonte(32, True),
        "grande": fonte(40, True),
        "sugestao": fonte(46, True),
        "normal": fonte(22),
        "normal_negrito": fonte(22, True),
        "pequena": fonte(17),
        "pequena_negrito": fonte(17, True),
    }


def criar_fundo():
    fundo = pygame.Surface((LARGURA_TELA, ALTURA_TELA))

    for y in range(ALTURA_TELA):
        fator = y / ALTURA_TELA
        cor = tuple(int(FUNDO_TOPO[i] + (FUNDO_BASE[i] - FUNDO_TOPO[i]) * fator) for i in range(3))
        pygame.draw.line(fundo, cor, (0, y), (LARGURA_TELA, y))

    sorteio = random.Random(7)
    for _ in range(70):
        x = sorteio.randint(0, LARGURA_TELA)
        y = sorteio.randint(0, ALTURA_TELA)
        brilho = sorteio.randint(50, 110)
        pygame.draw.circle(fundo, (brilho, brilho + 20, brilho + 70), (x, y), sorteio.choice([1, 1, 2]))

    return fundo


def criar_escurecimento():
    camada = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA)
    camada.fill((6, 8, 18, 175))
    return camada


def criar_recursos():
    return {
        "fontes": criar_fontes(),
        "fundo": criar_fundo(),
        "escurecer": criar_escurecimento(),
    }


def escrever(tela, fonte, texto, cor, posicao, ancora="topleft"):
    imagem = fonte.render(texto, True, cor)
    retangulo = imagem.get_rect(**{ancora: posicao})
    tela.blit(imagem, retangulo)
    return retangulo


def painel(tela, retangulo, cor=PAINEL, borda=BORDA, raio=16, sombra=True, espessura=2):
    if sombra:
        deslocado = retangulo.move(0, 5)
        pygame.draw.rect(tela, SOMBRA, deslocado, border_radius=raio)

    pygame.draw.rect(tela, cor, retangulo, border_radius=raio)

    if borda is not None:
        pygame.draw.rect(tela, borda, retangulo, espessura, border_radius=raio)


def desenhar_robo(tela, centro, escala, expressao, ticks):
    cx, cy = centro
    largura = int(96 * escala)
    altura = int(74 * escala)
    cabeca = pygame.Rect(0, 0, largura, altura)
    cabeca.center = (cx, cy)
    raio = int(18 * escala)

    cores_antena = {"neutro": AMARELO, "feliz": VERDE, "triste": VERMELHO}
    topo_antena = cabeca.top - int(16 * escala)
    pygame.draw.line(tela, DESTAQUE, (cx, cabeca.top), (cx, topo_antena), 3)
    pygame.draw.circle(tela, cores_antena[expressao], (cx, topo_antena), int(6 * escala))

    pygame.draw.rect(tela, SOMBRA, cabeca.move(0, 4), border_radius=raio)
    pygame.draw.rect(tela, PAINEL_CLARO, cabeca, border_radius=raio)
    pygame.draw.rect(tela, DESTAQUE, cabeca, 3, border_radius=raio)

    pygame.draw.rect(tela, DESTAQUE, pygame.Rect(0, 0, int(10 * escala), int(22 * escala)).move(cabeca.left - int(10 * escala), cy - int(11 * escala)), border_radius=4)
    pygame.draw.rect(tela, DESTAQUE, pygame.Rect(0, 0, int(10 * escala), int(22 * escala)).move(cabeca.right, cy - int(11 * escala)), border_radius=4)

    olho_y = cabeca.centery - int(9 * escala)
    afastamento = int(22 * escala)
    tamanho_olho = int(9 * escala)
    piscando = (ticks // 140) % 24 == 0

    for lado in (-1, 1):
        olho_x = cx + lado * afastamento
        if expressao == "triste":
            pygame.draw.line(tela, VERMELHO, (olho_x - tamanho_olho // 2 - 2, olho_y - tamanho_olho // 2 - 2), (olho_x + tamanho_olho // 2 + 2, olho_y + tamanho_olho // 2 + 2), 3)
            pygame.draw.line(tela, VERMELHO, (olho_x - tamanho_olho // 2 - 2, olho_y + tamanho_olho // 2 + 2), (olho_x + tamanho_olho // 2 + 2, olho_y - tamanho_olho // 2 - 2), 3)
        elif piscando:
            pygame.draw.line(tela, TEXTO, (olho_x - tamanho_olho, olho_y), (olho_x + tamanho_olho, olho_y), 3)
        else:
            pygame.draw.circle(tela, TEXTO, (olho_x, olho_y), tamanho_olho)
            pygame.draw.circle(tela, FUNDO_TOPO, (olho_x + 1, olho_y + 1), max(tamanho_olho // 2, 2))

    boca_y = cabeca.centery + int(14 * escala)
    boca = pygame.Rect(0, 0, int(34 * escala), int(22 * escala))
    boca.center = (cx, boca_y)

    if expressao == "feliz":
        pygame.draw.arc(tela, VERDE, boca, math.pi, 2 * math.pi, 3)
    elif expressao == "triste":
        boca.center = (cx, boca_y + int(8 * escala))
        pygame.draw.arc(tela, VERMELHO, boca, 0, math.pi, 3)
    else:
        pygame.draw.line(tela, TEXTO_SUAVE, (cx - int(14 * escala), boca_y + 4), (cx + int(14 * escala), boca_y + 4), 3)


def desenhar_forca(tela, area, erros, tremor, perdeu):
    deslocamento_x = random.randint(-4, 4) if tremor > 0 else 0
    deslocamento_y = random.randint(-3, 3) if tremor > 0 else 0

    x0 = area.x + (area.width - 260) // 2 + deslocamento_x
    base_y = area.bottom - 28 + deslocamento_y
    topo_y = area.y + 30 + deslocamento_y
    poste_x = x0 + 50
    braco_x = poste_x + 150

    pygame.draw.line(tela, FORCA_COR, (x0, base_y), (x0 + 260, base_y), 10)
    pygame.draw.line(tela, FORCA_COR, (poste_x, base_y), (poste_x, topo_y), 10)
    pygame.draw.line(tela, FORCA_COR, (poste_x - 5, topo_y), (braco_x, topo_y), 10)
    pygame.draw.line(tela, FORCA_COR, (poste_x, topo_y + 50), (poste_x + 50, topo_y), 6)

    corda_fim = topo_y + 34
    pygame.draw.line(tela, CORDA_COR, (braco_x, topo_y), (braco_x, corda_fim), 4)

    raio_cabeca = 26
    cabeca_y = corda_fim + raio_cabeca
    tronco_ini = cabeca_y + raio_cabeca
    tronco_fim = tronco_ini + 80
    cor_boneco = VERMELHO if perdeu else TEXTO

    if erros >= 1:
        pygame.draw.circle(tela, cor_boneco, (braco_x, cabeca_y), raio_cabeca, 4)
        if perdeu:
            for lado in (-1, 1):
                ox = braco_x + lado * 9
                pygame.draw.line(tela, cor_boneco, (ox - 4, cabeca_y - 9), (ox + 4, cabeca_y - 1), 2)
                pygame.draw.line(tela, cor_boneco, (ox - 4, cabeca_y - 1), (ox + 4, cabeca_y - 9), 2)
    if erros >= 2:
        pygame.draw.line(tela, cor_boneco, (braco_x, tronco_ini), (braco_x, tronco_fim), 4)
    if erros >= 3:
        pygame.draw.line(tela, cor_boneco, (braco_x, tronco_ini + 16), (braco_x - 40, tronco_ini + 52), 4)
    if erros >= 4:
        pygame.draw.line(tela, cor_boneco, (braco_x, tronco_ini + 16), (braco_x + 40, tronco_ini + 52), 4)
    if erros >= 5:
        pygame.draw.line(tela, cor_boneco, (braco_x, tronco_fim), (braco_x - 32, tronco_fim + 60), 4)
    if erros >= 6:
        pygame.draw.line(tela, cor_boneco, (braco_x, tronco_fim), (braco_x + 32, tronco_fim + 60), 4)


def desenhar_barra_tempo(tela, retangulo, fracao, ticks):
    fracao = max(0.0, min(1.0, fracao))
    pygame.draw.rect(tela, PAINEL, retangulo, border_radius=8)

    if fracao > 0.5:
        cor = VERDE
    elif fracao > 0.25:
        cor = AMARELO
    else:
        cor = VERMELHO if (ticks // 250) % 2 == 0 else (255, 150, 150)

    preenchido = retangulo.copy()
    preenchido.width = int(retangulo.width * fracao)

    if preenchido.width > 0:
        pygame.draw.rect(tela, cor, preenchido, border_radius=8)

    pygame.draw.rect(tela, BORDA, retangulo, 2, border_radius=8)


def desenhar_teclado(tela, fontes, area, palavra, usadas, sugestao, ticks, ativo):
    largura_tecla = 40
    altura_tecla = 36
    espaco = 6
    espaco_linha = 8
    topo = area.y + 12

    for indice_linha, linha in enumerate(LINHAS_TECLADO):
        largura_linha = len(linha) * largura_tecla + (len(linha) - 1) * espaco
        x = area.centerx - largura_linha // 2
        y = topo + indice_linha * (altura_tecla + espaco_linha)

        for letra in linha:
            tecla = pygame.Rect(x, y, largura_tecla, altura_tecla)

            if letra in usadas:
                cor_fundo = VERDE if letra in palavra else VERMELHO
                cor_texto = FUNDO_TOPO
                borda = None
            else:
                cor_fundo = PAINEL_CLARO
                cor_texto = TEXTO
                borda = None

            pygame.draw.rect(tela, cor_fundo, tecla, border_radius=8)

            if ativo and letra == sugestao and letra not in usadas:
                pulso = 2 + int(1.5 * (1 + math.sin(ticks / 160)))
                pygame.draw.rect(tela, DESTAQUE, tecla.inflate(4, 4), pulso, border_radius=10)
            elif borda is not None:
                pygame.draw.rect(tela, borda, tecla, 2, border_radius=8)

            escrever(tela, fontes["normal_negrito"], letra, cor_texto, tecla.center, "center")
            x += largura_tecla + espaco


def desenhar_palavra(tela, fontes, palavra, usadas, revelar, y):
    quantidade = len(palavra)
    espaco = 8
    largura_max = 900
    largura = min(56, (largura_max - espaco * (quantidade - 1)) // quantidade)
    altura = min(largura + 10, 64)
    total = quantidade * largura + (quantidade - 1) * espaco
    x = (LARGURA_TELA - total) // 2

    for letra in palavra:
        casa = pygame.Rect(x, y, largura, altura)
        descoberta = letra in usadas

        if descoberta:
            pygame.draw.rect(tela, SOMBRA, casa.move(0, 4), border_radius=10)
            pygame.draw.rect(tela, PAINEL_CLARO, casa, border_radius=10)
            pygame.draw.rect(tela, DESTAQUE, casa, 2, border_radius=10)
            escrever(tela, fontes["grande"], letra, TEXTO, casa.center, "center")
        else:
            pygame.draw.rect(tela, PAINEL, casa, border_radius=10)
            pygame.draw.rect(tela, BORDA, casa, 2, border_radius=10)
            if revelar:
                escrever(tela, fontes["grande"], letra, VERMELHO, casa.center, "center")

        x += largura + espaco


def desenhar_toast(tela, fontes, texto, tipo, centro_y):
    cores = {"ok": VERDE, "erro": VERMELHO, "info": AMARELO}
    cor = cores.get(tipo, TEXTO)
    imagem = fontes["normal"].render(texto, True, TEXTO)
    largura = imagem.get_width() + 56
    caixa = pygame.Rect(0, 0, largura, 34)
    caixa.center = (LARGURA_TELA // 2, centro_y)
    painel(tela, caixa, cor=PAINEL, borda=cor, raio=17, sombra=False)
    pygame.draw.circle(tela, cor, (caixa.x + 20, caixa.centery), 6)
    tela.blit(imagem, (caixa.x + 36, caixa.centery - imagem.get_height() // 2))


def desenhar_atalhos(tela, fontes, atalhos, y):
    itens = []
    largura_total = 0

    for tecla, descricao in atalhos:
        img_tecla = fontes["pequena_negrito"].render(tecla, True, TEXTO)
        img_descricao = fontes["pequena"].render(descricao, True, TEXTO_SUAVE)
        largura_tecla = img_tecla.get_width() + 18
        itens.append((img_tecla, img_descricao, largura_tecla))
        largura_total += largura_tecla + 8 + img_descricao.get_width()

    largura_total += 26 * (len(itens) - 1)
    x = (LARGURA_TELA - largura_total) // 2

    for img_tecla, img_descricao, largura_tecla in itens:
        caixa = pygame.Rect(x, y - 13, largura_tecla, 26)
        pygame.draw.rect(tela, PAINEL_CLARO, caixa, border_radius=7)
        pygame.draw.rect(tela, BORDA, caixa, 2, border_radius=7)
        tela.blit(img_tecla, img_tecla.get_rect(center=caixa.center))
        x += largura_tecla + 8
        tela.blit(img_descricao, img_descricao.get_rect(midleft=(x, y)))
        x += img_descricao.get_width() + 26
