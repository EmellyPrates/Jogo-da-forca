LARGURA_TELA = 960
ALTURA_TELA = 640
FPS = 60

TITULO_JOGO = "IA FORC-A"

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (212, 212, 212)
FUNDO_TOPO = (16, 20, 38)
FUNDO_BASE = (38, 28, 70)
PAINEL = (30, 36, 66)
PAINEL_CLARO = (58, 66, 108)
BORDA = (74, 84, 132)
SOMBRA = (8, 10, 22)
TEXTO = (236, 240, 252)
TEXTO_SUAVE = (150, 160, 196)
DESTAQUE = (96, 200, 255)
ROXO = (160, 130, 255)
VERDE = (96, 214, 140)
VERMELHO = (246, 100, 110)
AMARELO = (248, 208, 96)
OURO = (255, 205, 80)
PRATA = (200, 208, 224)
BRONZE = (214, 146, 96)
FORCA_COR = (196, 160, 112)
CORDA_COR = (226, 226, 236)

MAX_ERROS = 6
PALAVRAS_POR_PARTIDA = 5
PONTOS_ACERTO = 10
CUSTO_CONFERIR = 5
SEGUNDOS_POR_BONUS = 5
TAMANHO_MAX_NOME = 12
LIMITE_RANKING = 10

NIVEIS = [
    {
        "nome": "Fácil",
        "tempo": 90,
        "chance_erro": 0.15,
        "min_letras": 4,
        "max_letras": 9,
        "multiplicador": 1,
        "cor": VERDE,
    },
    {
        "nome": "Médio",
        "tempo": 60,
        "chance_erro": 0.30,
        "min_letras": 4,
        "max_letras": 14,
        "multiplicador": 2,
        "cor": AMARELO,
    },
    {
        "nome": "Difícil",
        "tempo": 40,
        "chance_erro": 0.45,
        "min_letras": 9,
        "max_letras": 20,
        "multiplicador": 3,
        "cor": VERMELHO,
    },
]

CAMINHO_RECORDE = "data/recorde.txt"
CAMINHO_RANKING = "data/ranking.txt"
CAMINHO_PALAVRAS = "data/palavras.txt"
CAMINHO_SPRITES = "assets/imagens/spritesheet.bmp"
