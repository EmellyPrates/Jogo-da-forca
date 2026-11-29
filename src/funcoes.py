import math
import random


def calcular_pontos(pontos_atual, pontos_ganhos):
    """Soma os pontos ganhos à pontuação atual."""
    return pontos_atual + pontos_ganhos


def tomar_dano(vida_atual, dano):
    """Reduz a vida atual com base no dano recebido."""
    return vida_atual - dano


def jogador_perdeu(vidas):
    """Indica se o jogador ficou sem vidas."""
    return vidas <= 0


def limitar_valor(valor, minimo, maximo):
    """Mantém um valor dentro do intervalo [minimo, maximo]."""
    if valor < minimo:
        return minimo
    if valor > maximo:
        return maximo
    return valor


def verificar_colisao(retangulo_1, retangulo_2):
    """Verifica sobreposição entre dois retângulos do Pygame."""
    return retangulo_1.colliderect(retangulo_2)

ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def letra_valida(letra):
    return len(letra) == 1 and letra in ALFABETO


def sortear_palavras(palavras, quantidade, rng=random):
    return rng.sample(palavras, min(quantidade, len(palavras)))


def mascarar_palavra(palavra, usadas):
    return " ".join(letra if letra in usadas else "_" for letra in palavra)


def palavra_completa(palavra, usadas):
    return all(letra in usadas for letra in palavra)


def contar_ocorrencias(letra, palavra):
    return palavra.count(letra)


def escolher_sugestao_ia(palavra, usadas, chance_erro, rng=random):
    disponiveis = [letra for letra in ALFABETO if letra not in usadas]
    certas = [letra for letra in disponiveis if letra in palavra]
    erradas = [letra for letra in disponiveis if letra not in palavra]

    if rng.random() < chance_erro and erradas:
        return rng.choice(erradas)

    if certas:
        return rng.choice(certas)

    if erradas:
        return rng.choice(erradas)

    return ""


def sugestao_esta_certa(sugestao, palavra):
    return sugestao in palavra


def cobrar_conferencia(pontos, custo):
    return limitar_valor(pontos - custo, 0, pontos)


def filtrar_palavras_por_nivel(palavras, minimo, maximo):
    return [item for item in palavras if minimo <= len(item[0]) <= maximo]


def montar_palavras_da_partida(palavras, nivel, quantidade, rng=random):
    candidatas = filtrar_palavras_por_nivel(palavras, nivel["min_letras"], nivel["max_letras"])

    if len(candidatas) < quantidade:
        candidatas = palavras

    return sortear_palavras(candidatas, quantidade, rng)


def calcular_bonus_tempo(tempo_restante, segundos_por_bonus):
    return int(max(tempo_restante, 0) // segundos_por_bonus)


def formatar_tempo(segundos):
    total = max(math.ceil(segundos), 0)
    return f"{total // 60}:{total % 60:02d}"


def caractere_nome_valido(caractere):
    return len(caractere) == 1 and (caractere.isalnum() or caractere == " ")


def nome_valido(nome):
    return len(nome.strip()) > 0


def inserir_no_ranking(ranking, nome, pontos, nivel, limite):
    if pontos <= 0:
        return list(ranking), None

    novo = sorted(ranking, key=lambda entrada: -entrada[1])
    posicao = sum(1 for entrada in novo if entrada[1] >= pontos)
    novo.insert(posicao, (nome, pontos, nivel))

    if posicao >= limite:
        return novo[:limite], None

    return novo[:limite], posicao
