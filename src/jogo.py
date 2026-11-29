import pygame

from src.config import (
    LARGURA_TELA,
    ALTURA_TELA,
    FPS,
    TITULO_JOGO,
    MAX_ERROS,
    NIVEIS,
    PALAVRAS_POR_PARTIDA,
    PONTOS_ACERTO,
    CUSTO_CONFERIR,
    SEGUNDOS_POR_BONUS,
    TAMANHO_MAX_NOME,
    LIMITE_RANKING,
    CAMINHO_RECORDE,
    CAMINHO_RANKING,
    CAMINHO_PALAVRAS,
)
from src.funcoes import (
    calcular_pontos,
    tomar_dano,
    jogador_perdeu,
    cobrar_conferencia,
    montar_palavras_da_partida,
    palavra_completa,
    contar_ocorrencias,
    escolher_sugestao_ia,
    sugestao_esta_certa,
    letra_valida,
    calcular_bonus_tempo,
    caractere_nome_valido,
    nome_valido,
    inserir_no_ranking,
)
from src.dados import (
    carregar_recorde,
    salvar_recorde,
    carregar_palavras,
    carregar_ranking,
    salvar_ranking,
)
from src.desenho import criar_recursos
from src.telas import desenhar_tela

FASES_FINAIS = ("vitoria", "derrota")


def criar_estado(palavras, recorde, ranking):
    return {
        "todas": palavras,
        "nome": "",
        "nivel": 1,
        "fase": "menu",
        "fase_anterior": "menu",
        "ranking": ranking,
        "posicao": None,
        "recorde": recorde,
        "mensagem": ("Digite seu nome e escolha o nível.", "info"),
        "palavras": [("", "")],
        "indice": 0,
        "usadas": [],
        "vidas": MAX_ERROS,
        "pontos": 0,
        "tempo": 0.0,
        "tremor": 0.0,
        "motivo": "",
        "sugestao": "",
        "sugestao_certa": False,
        "conferida": False,
    }


def nivel_atual(estado):
    return NIVEIS[estado["nivel"]]


def palavra_atual(estado):
    return estado["palavras"][estado["indice"]][0]


def gerar_sugestao(estado):
    palavra = palavra_atual(estado)
    chance = nivel_atual(estado)["chance_erro"]
    estado["sugestao"] = escolher_sugestao_ia(palavra, estado["usadas"], chance)
    estado["sugestao_certa"] = sugestao_esta_certa(estado["sugestao"], palavra)
    estado["conferida"] = False


def iniciar_partida(estado):
    nivel = nivel_atual(estado)
    estado["nome"] = estado["nome"].strip()
    estado["palavras"] = montar_palavras_da_partida(estado["todas"], nivel, PALAVRAS_POR_PARTIDA)
    estado["indice"] = 0
    estado["usadas"] = []
    estado["vidas"] = MAX_ERROS
    estado["pontos"] = 0
    estado["tempo"] = float(nivel["tempo"])
    estado["tremor"] = 0.0
    estado["motivo"] = ""
    estado["posicao"] = None
    estado["fase"] = "jogando"
    estado["mensagem"] = (f"Boa sorte, {estado['nome']}! Descubra a palavra antes do tempo acabar.", "info")
    gerar_sugestao(estado)


def voltar_ao_menu(estado):
    estado["fase"] = "menu"
    estado["posicao"] = None
    estado["mensagem"] = ("Escolha o nível e aperte ENTER para jogar.", "info")


def abrir_ranking(estado):
    estado["fase_anterior"] = estado["fase"]
    estado["fase"] = "ranking"


def fechar_ranking(estado):
    estado["fase"] = estado["fase_anterior"]


def registrar_recorde(estado):
    if estado["pontos"] > estado["recorde"]:
        estado["recorde"] = estado["pontos"]
        salvar_recorde(CAMINHO_RECORDE, estado["recorde"])


def registrar_no_ranking(estado):
    ranking, posicao = inserir_no_ranking(
        estado["ranking"], estado["nome"], estado["pontos"], nivel_atual(estado)["nome"], LIMITE_RANKING
    )
    estado["posicao"] = posicao

    if posicao is not None:
        estado["ranking"] = ranking
        salvar_ranking(CAMINHO_RANKING, ranking)


def finalizar_partida(estado, fase, mensagem):
    estado["fase"] = fase
    estado["mensagem"] = mensagem
    registrar_recorde(estado)
    registrar_no_ranking(estado)


def verificar_fim_da_palavra(estado):
    palavra = palavra_atual(estado)

    if palavra_completa(palavra, estado["usadas"]):
        bonus = calcular_bonus_tempo(estado["tempo"], SEGUNDOS_POR_BONUS)
        estado["pontos"] = calcular_pontos(estado["pontos"], bonus)
        ultima = estado["indice"] == len(estado["palavras"]) - 1

        if ultima:
            finalizar_partida(estado, "vitoria", (f"Todas as palavras descobertas! Bônus de tempo: +{bonus}", "ok"))
        else:
            estado["fase"] = "palavra_completa"
            estado["mensagem"] = (f"Palavra descoberta! Bônus de tempo: +{bonus}. Aperte ENTER.", "ok")
    elif jogador_perdeu(estado["vidas"]):
        estado["motivo"] = "boneco"
        finalizar_partida(estado, "derrota", ("O boneco foi completado. Fim de jogo.", "erro"))
    else:
        gerar_sugestao(estado)


def jogar_letra(estado, letra, pela_ia=False):
    if estado["fase"] != "jogando":
        return

    if letra in estado["usadas"]:
        estado["mensagem"] = (f"A letra {letra} já foi usada.", "info")
        return

    palavra = palavra_atual(estado)
    estado["usadas"].append(letra)

    if letra in palavra:
        ganho = PONTOS_ACERTO * nivel_atual(estado)["multiplicador"]
        estado["pontos"] = calcular_pontos(estado["pontos"], ganho)
        vezes = contar_ocorrencias(letra, palavra)
        autor = "A IA acertou!" if pela_ia else "Acertou!"
        estado["mensagem"] = (f"{autor} A letra {letra} aparece {vezes}x. +{ganho} pontos.", "ok")
    else:
        estado["vidas"] = tomar_dano(estado["vidas"], 1)
        estado["tremor"] = 0.35
        if pela_ia:
            estado["mensagem"] = (f"A IA errou! Você aceitou {letra} sem conferir.", "erro")
        else:
            estado["mensagem"] = (f"A letra {letra} não está na palavra.", "erro")

    verificar_fim_da_palavra(estado)


def aceitar_sugestao(estado):
    if estado["fase"] == "jogando":
        jogar_letra(estado, estado["sugestao"], pela_ia=True)


def conferir_sugestao(estado):
    if estado["fase"] != "jogando":
        return

    if estado["conferida"]:
        estado["mensagem"] = ("Essa sugestão já foi conferida.", "info")
        return

    estado["pontos"] = cobrar_conferencia(estado["pontos"], CUSTO_CONFERIR)
    estado["conferida"] = True

    if estado["sugestao_certa"]:
        estado["mensagem"] = (f"Conferência feita (-{CUSTO_CONFERIR}): a sugestão está correta.", "ok")
    else:
        estado["mensagem"] = (f"Conferência feita (-{CUSTO_CONFERIR}): a IA errou desta vez!", "erro")


def avancar_palavra(estado):
    if estado["fase"] != "palavra_completa":
        return

    estado["indice"] += 1
    estado["usadas"] = []
    estado["vidas"] = MAX_ERROS
    estado["tempo"] = float(nivel_atual(estado)["tempo"])
    estado["fase"] = "jogando"
    estado["mensagem"] = ("Nova palavra! O relógio recomeçou.", "info")
    gerar_sugestao(estado)


def atualizar(estado, dt):
    if estado["tremor"] > 0:
        estado["tremor"] = max(0.0, estado["tremor"] - dt)

    if estado["fase"] != "jogando":
        return

    estado["tempo"] -= dt

    if estado["tempo"] <= 0:
        estado["tempo"] = 0.0
        estado["motivo"] = "tempo"
        finalizar_partida(estado, "derrota", ("O tempo acabou!", "erro"))


def tecla_menu(estado, evento):
    if evento.key == pygame.K_ESCAPE:
        return None

    if evento.key == pygame.K_BACKSPACE:
        estado["nome"] = estado["nome"][:-1]
    elif evento.key in (pygame.K_LEFT, pygame.K_UP):
        estado["nivel"] = (estado["nivel"] - 1) % len(NIVEIS)
    elif evento.key in (pygame.K_RIGHT, pygame.K_DOWN):
        estado["nivel"] = (estado["nivel"] + 1) % len(NIVEIS)
    elif evento.key == pygame.K_TAB:
        abrir_ranking(estado)
    elif evento.key == pygame.K_RETURN:
        if nome_valido(estado["nome"]):
            iniciar_partida(estado)
        else:
            estado["mensagem"] = ("Digite seu nome para começar.", "erro")
    else:
        caractere = evento.unicode
        if caractere == " " and estado["nome"] == "":
            return estado
        if caractere_nome_valido(caractere) and len(estado["nome"]) < TAMANHO_MAX_NOME:
            estado["nome"] += caractere

    return estado


def tecla_ranking(estado, evento):
    if evento.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_TAB):
        fechar_ranking(estado)

    return estado


def tecla_jogo(estado, evento):
    if evento.key == pygame.K_ESCAPE:
        return None

    em_fim = estado["fase"] in FASES_FINAIS

    if evento.key == pygame.K_RETURN:
        if estado["fase"] == "palavra_completa":
            avancar_palavra(estado)
        else:
            aceitar_sugestao(estado)
    elif evento.key == pygame.K_TAB:
        if em_fim:
            abrir_ranking(estado)
        else:
            conferir_sugestao(estado)
    elif evento.key == pygame.K_r and em_fim:
        iniciar_partida(estado)
    elif evento.key == pygame.K_m and em_fim:
        voltar_ao_menu(estado)
    elif pygame.K_a <= evento.key <= pygame.K_z:
        letra = chr(evento.key).upper()
        if letra_valida(letra):
            jogar_letra(estado, letra)

    return estado


def processar_evento_tecla(estado, evento):
    if estado["fase"] == "menu":
        return tecla_menu(estado, evento)
    if estado["fase"] == "ranking":
        return tecla_ranking(estado, evento)
    return tecla_jogo(estado, evento)


def processar_eventos(estado):
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            return None

        if evento.type == pygame.KEYDOWN:
            estado = processar_evento_tecla(estado, evento)
            if estado is None:
                return None

    return estado


def executar_jogo():
    pygame.init()

    palavras = carregar_palavras(CAMINHO_PALAVRAS)
    if not palavras:
        print(f"Nenhuma palavra encontrada em {CAMINHO_PALAVRAS}.")
        pygame.quit()
        return

    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption(TITULO_JOGO)
    relogio = pygame.time.Clock()
    recursos = criar_recursos()

    estado = criar_estado(palavras, carregar_recorde(CAMINHO_RECORDE), carregar_ranking(CAMINHO_RANKING))
    ultimo_estado = estado

    while estado is not None:
        dt = min(relogio.tick(FPS) / 1000, 0.1)

        estado = processar_eventos(estado)
        if estado is None:
            break

        atualizar(estado, dt)
        ultimo_estado = estado
        desenhar_tela(tela, recursos, estado)

    registrar_recorde(ultimo_estado)
    pygame.quit()
