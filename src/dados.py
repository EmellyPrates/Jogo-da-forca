def salvar_recorde(caminho_arquivo, pontuacao):
    """Salva a pontuação recorde em arquivo texto."""
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(str(pontuacao))


def carregar_recorde(caminho_arquivo):
    """Carrega o recorde salvo; retorna 0 se não existir valor válido."""
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()

            if conteudo == "":
                return 0

            return int(conteudo)

    except (FileNotFoundError, ValueError):
        return 0


def carregar_palavras(caminho_arquivo):
    palavras = []

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()

                if ";" not in linha:
                    continue

                palavra, dica = linha.split(";", 1)
                palavra = palavra.strip().upper()

                if palavra.isalpha():
                    palavras.append((palavra, dica.strip()))

    except FileNotFoundError:
        return []

    return palavras


def carregar_ranking(caminho_arquivo):
    ranking = []

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(";")

                if len(partes) != 3:
                    continue

                nome, pontos, nivel = partes

                if pontos.isdigit():
                    ranking.append((nome, int(pontos), nivel))

    except FileNotFoundError:
        return []

    return sorted(ranking, key=lambda entrada: -entrada[1])


def salvar_ranking(caminho_arquivo, ranking):
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        for nome, pontos, nivel in ranking:
            arquivo.write(f"{nome};{pontos};{nivel}\n")
