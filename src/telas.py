import pygame

from src.config import (
    LARGURA_TELA,
    ALTURA_TELA,
    MAX_ERROS,
    NIVEIS,
    TAMANHO_MAX_NOME,
    LIMITE_RANKING,
    CUSTO_CONFERIR,
    PAINEL,
    PAINEL_CLARO,
    BORDA,
    TEXTO,
    TEXTO_SUAVE,
    DESTAQUE,
    ROXO,
    VERDE,
    VERMELHO,
    AMARELO,
    OURO,
    PRATA,
    BRONZE,
)
from src.funcoes import formatar_tempo
from src.desenho import (
    escrever,
    painel,
    desenhar_robo,
    desenhar_forca,
    desenhar_barra_tempo,
    desenhar_teclado,
    desenhar_palavra,
    desenhar_toast,
    desenhar_atalhos,
)

FASES_FINAIS = ("vitoria", "derrota")


def nivel_do_estado(estado):
    return NIVEIS[estado["nivel"]]


def expressao_da_ia(estado):
    if estado["fase"] == "derrota":
        return "triste"
    if estado["fase"] == "vitoria":
        return "feliz"
    if estado["conferida"]:
        return "feliz" if estado["sugestao_certa"] else "triste"
    return "neutro"


def desenhar_cabecalho(tela, fontes, estado):
    nivel = nivel_do_estado(estado)

    titulo = escrever(tela, fontes["titulo"], "IA FORC-A", DESTAQUE, (30, 10))

    selo = pygame.Rect(titulo.right + 14, 12, 96, 30)
    painel(tela, selo, cor=PAINEL, borda=nivel["cor"], raio=15, sombra=False)
    escrever(tela, fontes["pequena_negrito"], nivel["nome"].upper(), nivel["cor"], selo.center, "center")

    escrever(tela, fontes["normal"], estado["nome"], TEXTO_SUAVE, (selo.right + 14, selo.centery), "midleft")

    informacoes = [
        ("PALAVRA", f"{estado['indice'] + 1}/{len(estado['palavras'])}"),
        ("PONTOS", str(estado["pontos"])),
        ("RECORDE", str(estado["recorde"])),
    ]
    largura = 112
    x = LARGURA_TELA - 30 - largura * len(informacoes) - 10 * (len(informacoes) - 1)

    for rotulo, valor in informacoes:
        caixa = pygame.Rect(x, 8, largura, 50)
        painel(tela, caixa, sombra=False, raio=12)
        escrever(tela, fontes["pequena"], rotulo, TEXTO_SUAVE, (caixa.centerx, caixa.y + 14), "center")
        escrever(tela, fontes["normal_negrito"], valor, TEXTO, (caixa.centerx, caixa.y + 34), "center")
        x += largura + 10


def desenhar_tempo(tela, fontes, estado, ticks):
    nivel = nivel_do_estado(estado)
    fracao = estado["tempo"] / nivel["tempo"]
    escrever(tela, fontes["normal_negrito"], formatar_tempo(estado["tempo"]), TEXTO, (30, 79), "midleft")
    barra = pygame.Rect(92, 72, LARGURA_TELA - 92 - 30, 14)
    desenhar_barra_tempo(tela, barra, fracao, ticks)


def desenhar_dica(tela, fontes, dica):
    caixa = pygame.Rect(30, 98, LARGURA_TELA - 60, 40)
    painel(tela, caixa, sombra=False, raio=12)
    etiqueta = pygame.Rect(caixa.x + 8, caixa.y + 7, 62, 26)
    pygame.draw.rect(tela, ROXO, etiqueta, border_radius=8)
    escrever(tela, fontes["pequena_negrito"], "DICA", TEXTO, etiqueta.center, "center")
    escrever(tela, fontes["normal"], dica, TEXTO, (caixa.x + 84, caixa.centery), "midleft")


def desenhar_painel_ia(tela, fontes, estado, area, ticks):
    painel(tela, area)
    jogando = estado["fase"] == "jogando"

    desenhar_robo(tela, (area.x + 82, area.y + 86), 1.0, expressao_da_ia(estado), ticks)
    escrever(tela, fontes["pequena_negrito"], "IA ASSISTENTE SUGERE", TEXTO_SUAVE, (area.x + 160, area.y + 16))

    tile = pygame.Rect(area.x + 160, area.y + 44, 70, 70)
    pygame.draw.rect(tela, PAINEL_CLARO, tile, border_radius=14)
    pygame.draw.rect(tela, DESTAQUE if jogando else BORDA, tile, 3, border_radius=14)
    simbolo = estado["sugestao"] if jogando else "?"
    escrever(tela, fontes["sugestao"], simbolo, TEXTO if jogando else TEXTO_SUAVE, tile.center, "center")

    if not jogando:
        status, cor = "Aguardando...", TEXTO_SUAVE
    elif not estado["conferida"]:
        status, cor = "Sugestão não conferida", AMARELO
    elif estado["sugestao_certa"]:
        status, cor = "Conferida: CORRETA", VERDE
    else:
        status, cor = "Conferida: ERRADA", VERMELHO

    escrever(tela, fontes["normal_negrito"], status, cor, (tile.right + 18, tile.y + 20), "midleft")
    escrever(tela, fontes["pequena"], "Confie, mas confira.", TEXTO_SUAVE, (tile.right + 18, tile.y + 48), "midleft")

    escrever(
        tela,
        fontes["pequena"],
        f"ENTER aceita   TAB confere (-{CUSTO_CONFERIR})",
        TEXTO_SUAVE,
        (area.x + 160, area.bottom - 24),
        "midleft",
    )


def desenhar_rodape_jogo(tela, fontes, estado):
    if estado["fase"] == "palavra_completa":
        atalhos = [("ENTER", "Próxima palavra"), ("ESC", "Sair")]
    elif estado["fase"] in FASES_FINAIS:
        atalhos = [("R", "Jogar de novo"), ("M", "Menu"), ("TAB", "Ranking")]
    else:
        atalhos = [("A-Z", "Chutar letra"), ("ENTER", "Aceitar IA"), ("TAB", "Conferir IA"), ("ESC", "Sair")]

    desenhar_atalhos(tela, fontes, atalhos, ALTURA_TELA - 20)


def desenhar_cartao_final(tela, fontes, estado):
    vitoria = estado["fase"] == "vitoria"
    cor = VERDE if vitoria else VERMELHO
    caixa = pygame.Rect(0, 0, 640, 270)
    caixa.center = (LARGURA_TELA // 2, 300)
    painel(tela, caixa, borda=cor, espessura=3, raio=22)

    if vitoria:
        titulo = "Vitória!"
    elif estado["motivo"] == "tempo":
        titulo = "Tempo esgotado!"
    else:
        titulo = "Fim de jogo"

    escrever(tela, fontes["logo"], titulo, cor, (caixa.centerx, caixa.y + 52), "center")

    if not vitoria:
        palavra = estado["palavras"][estado["indice"]][0]
        escrever(tela, fontes["normal"], f"A palavra era: {palavra}", TEXTO, (caixa.centerx, caixa.y + 102), "center")
    else:
        escrever(tela, fontes["normal"], "Você descobriu todas as palavras!", TEXTO, (caixa.centerx, caixa.y + 102), "center")

    escrever(tela, fontes["grande"], f"{estado['pontos']} pontos", TEXTO, (caixa.centerx, caixa.y + 152), "center")

    if estado["posicao"] is not None:
        texto = f"{estado['nome']}, você entrou no ranking em {estado['posicao'] + 1}º lugar!"
        cor_texto = OURO
    else:
        texto = "Faça mais pontos para entrar no top 10 do ranking."
        cor_texto = TEXTO_SUAVE

    escrever(tela, fontes["normal"], texto, cor_texto, (caixa.centerx, caixa.y + 206), "center")
    escrever(tela, fontes["pequena"], f"Nível {nivel_do_estado(estado)['nome']}", TEXTO_SUAVE, (caixa.centerx, caixa.y + 238), "center")


def tela_jogo(tela, recursos, estado):
    fontes = recursos["fontes"]
    ticks = pygame.time.get_ticks()
    palavra, dica = estado["palavras"][estado["indice"]]
    fase = estado["fase"]

    desenhar_cabecalho(tela, fontes, estado)
    desenhar_tempo(tela, fontes, estado, ticks)
    desenhar_dica(tela, fontes, dica)

    area_forca = pygame.Rect(30, 156, 370, 320)
    painel(tela, area_forca)
    desenhar_forca(tela, area_forca, MAX_ERROS - estado["vidas"], estado["tremor"], fase == "derrota")

    desenhar_painel_ia(tela, fontes, estado, pygame.Rect(420, 156, 510, 160), ticks)

    area_teclado = pygame.Rect(420, 330, 510, 146)
    painel(tela, area_teclado)
    desenhar_teclado(
        tela, fontes, area_teclado, palavra, estado["usadas"], estado["sugestao"], ticks, fase == "jogando"
    )

    desenhar_palavra(tela, fontes, palavra, estado["usadas"], fase == "derrota", 492)

    texto, tipo = estado["mensagem"]
    desenhar_toast(tela, fontes, texto, tipo, 586)
    desenhar_rodape_jogo(tela, fontes, estado)

    if fase in FASES_FINAIS:
        tela.blit(recursos["escurecer"], (0, 0))
        desenhar_cartao_final(tela, fontes, estado)
        desenhar_rodape_jogo(tela, fontes, estado)


def desenhar_cartao_nivel(tela, fontes, caixa, nivel, selecionado):
    cor_fundo = PAINEL_CLARO if selecionado else PAINEL
    painel(tela, caixa, cor=cor_fundo, borda=nivel["cor"] if selecionado else BORDA, espessura=3 if selecionado else 2, raio=14)
    escrever(tela, fontes["normal_negrito"], nivel["nome"], nivel["cor"], (caixa.centerx, caixa.y + 24), "center")
    linhas = [
        f"{nivel['tempo']} s por palavra",
        f"IA erra {int(nivel['chance_erro'] * 100)}%",
        f"Pontos x{nivel['multiplicador']}",
    ]
    for indice, linha in enumerate(linhas):
        escrever(tela, fontes["pequena"], linha, TEXTO if selecionado else TEXTO_SUAVE, (caixa.centerx, caixa.y + 52 + indice * 20), "center")


def tela_menu(tela, recursos, estado):
    fontes = recursos["fontes"]
    ticks = pygame.time.get_ticks()

    cartao = pygame.Rect(170, 24, 620, 570)
    painel(tela, cartao, raio=24)

    desenhar_robo(tela, (LARGURA_TELA // 2, 112), 1.1, "feliz", ticks)
    escrever(tela, fontes["logo"], "IA FORC-A", DESTAQUE, (LARGURA_TELA // 2, 192), "center")
    escrever(tela, fontes["normal"], "Jogo da forca sobre IA e uso responsável", TEXTO_SUAVE, (LARGURA_TELA // 2, 232), "center")

    escrever(tela, fontes["pequena_negrito"], "SEU NOME", TEXTO_SUAVE, (300, 268))
    campo = pygame.Rect(300, 290, 360, 48)
    pygame.draw.rect(tela, PAINEL, campo, border_radius=12)
    pygame.draw.rect(tela, DESTAQUE, campo, 3, border_radius=12)

    nome = estado["nome"]
    if nome:
        retangulo_nome = escrever(tela, fontes["normal_negrito"], nome, TEXTO, (campo.x + 16, campo.centery), "midleft")
        cursor_x = retangulo_nome.right + 3
    else:
        escrever(tela, fontes["normal"], "Digite seu nome", TEXTO_SUAVE, (campo.x + 16, campo.centery), "midleft")
        cursor_x = campo.x + 16

    if (ticks // 500) % 2 == 0:
        pygame.draw.line(tela, TEXTO, (cursor_x, campo.y + 12), (cursor_x, campo.bottom - 12), 2)

    escrever(tela, fontes["pequena"], f"{len(nome)}/{TAMANHO_MAX_NOME}", TEXTO_SUAVE, (campo.right - 12, campo.centery), "midright")

    escrever(tela, fontes["pequena_negrito"], "NÍVEL", TEXTO_SUAVE, (210, 360))
    largura = 176
    espaco = 14
    inicio = (LARGURA_TELA - (3 * largura + 2 * espaco)) // 2
    for indice, nivel in enumerate(NIVEIS):
        caixa = pygame.Rect(inicio + indice * (largura + espaco), 382, largura, 118)
        desenhar_cartao_nivel(tela, fontes, caixa, nivel, indice == estado["nivel"])

    texto, tipo = estado["mensagem"]
    desenhar_toast(tela, fontes, texto, tipo, 540)

    desenhar_atalhos(
        tela, fontes, [("ENTER", "Jogar"), ("< >", "Nível"), ("TAB", "Ranking"), ("ESC", "Sair")], ALTURA_TELA - 20
    )


def cor_da_medalha(posicao):
    if posicao == 0:
        return OURO
    if posicao == 1:
        return PRATA
    if posicao == 2:
        return BRONZE
    return PAINEL_CLARO


def cor_do_nivel(nome):
    for nivel in NIVEIS:
        if nivel["nome"] == nome:
            return nivel["cor"]
    return TEXTO


def tela_ranking(tela, recursos, estado):
    fontes = recursos["fontes"]
    cartao = pygame.Rect(170, 24, 620, 570)
    painel(tela, cartao, raio=24)

    escrever(tela, fontes["logo"], "Ranking", OURO, (LARGURA_TELA // 2, 76), "center")
    escrever(tela, fontes["normal"], f"Os {LIMITE_RANKING} melhores jogadores", TEXTO_SUAVE, (LARGURA_TELA // 2, 118), "center")

    topo = 150
    escrever(tela, fontes["pequena_negrito"], "#", TEXTO_SUAVE, (225, topo), "center")
    escrever(tela, fontes["pequena_negrito"], "JOGADOR", TEXTO_SUAVE, (270, topo), "midleft")
    escrever(tela, fontes["pequena_negrito"], "NÍVEL", TEXTO_SUAVE, (540, topo), "midleft")
    escrever(tela, fontes["pequena_negrito"], "PONTOS", TEXTO_SUAVE, (745, topo), "midright")

    if not estado["ranking"]:
        escrever(tela, fontes["normal"], "Ainda não há pontuações.", TEXTO, (LARGURA_TELA // 2, 300), "center")
        escrever(tela, fontes["normal"], "Jogue uma partida para ser o primeiro!", TEXTO_SUAVE, (LARGURA_TELA // 2, 336), "center")

    for indice, (nome, pontos, nivel) in enumerate(estado["ranking"][:LIMITE_RANKING]):
        linha = pygame.Rect(200, topo + 20 + indice * 38, 560, 34)
        destaque = estado["posicao"] == indice
        cor_linha = PAINEL_CLARO if destaque else (PAINEL if indice % 2 == 0 else (36, 42, 76))
        pygame.draw.rect(tela, cor_linha, linha, border_radius=10)
        if destaque:
            pygame.draw.rect(tela, DESTAQUE, linha, 2, border_radius=10)

        medalha = (225, linha.centery)
        pygame.draw.circle(tela, cor_da_medalha(indice), medalha, 13)
        cor_numero = (20, 24, 44) if indice < 3 else TEXTO
        escrever(tela, fontes["pequena_negrito"], str(indice + 1), cor_numero, medalha, "center")

        escrever(tela, fontes["normal_negrito"], nome, TEXTO, (270, linha.centery), "midleft")
        escrever(tela, fontes["normal"], nivel, cor_do_nivel(nivel), (540, linha.centery), "midleft")
        escrever(tela, fontes["normal_negrito"], str(pontos), TEXTO, (745, linha.centery), "midright")

    desenhar_atalhos(tela, fontes, [("ENTER", "Voltar"), ("ESC", "Voltar")], ALTURA_TELA - 20)


def desenhar_tela(tela, recursos, estado):
    tela.blit(recursos["fundo"], (0, 0))

    if estado["fase"] == "menu":
        tela_menu(tela, recursos, estado)
    elif estado["fase"] == "ranking":
        tela_ranking(tela, recursos, estado)
    else:
        tela_jogo(tela, recursos, estado)

    pygame.display.flip()
