# IA FORC-A

Projeto final da disciplina de Introdução a Algoritmos/Programação, desenvolvido com Python e Pygame.

## Integrantes do grupo

- Bruno Calazans dos Reis
- Emelly Vitória Prates Maciel
- Júlia Vitória Santiado Assunção
- Ruan Pablo Silva Pinto

## Estrutura do projeto

- `main.py`: ponto de entrada da aplicação.
- `src/`: código-fonte principal do jogo.
  - `jogo.py`: loop principal, estado da partida, eventos e regras de interação.
  - `funcoes.py`: regras puras (sem Pygame), fáceis de testar.
  - `desenho.py`: elementos visuais reutilizáveis (fundo, painéis, robô, forca, teclado, palavra).
  - `telas.py`: composição de cada tela (menu, jogo, fim de partida e ranking).
  - `dados.py`: leitura e gravação de arquivos (palavras, recorde e ranking).
  - `config.py`: constantes (tela, cores, níveis, regras, caminhos).
- `data/`: `palavras.txt` (formato `PALAVRA;dica`), `recorde.txt` e `ranking.txt`.
- `tests/`: testes unitários com `pytest`.
- `docs/`: proposta do jogo e registro de mudanças de planejamento.

## Descrição do jogo

Jogo da forca sobre inteligência artificial e uso responsável. Uma "IA assistente" sugere uma letra a cada jogada, mas às vezes a sugestão está errada. O jogador decide se confia na IA, se confere a sugestão antes (gastando pontos) ou se escolhe outra letra. Cada palavra tem um cronômetro, e o nível escolhido muda o tempo e a dificuldade.

## Objetivo do jogador

Descobrir 5 palavras sem completar o boneco da forca e sem deixar o tempo acabar, fazendo o máximo de pontos para entrar no ranking.

## Regras do jogo

- O jogador digita o nome e escolhe o nível na tela inicial.
- Cada palavra permite até 6 erros; no sexto erro o boneco é completado e a partida acaba.
- Se o tempo da palavra acabar, a partida também acaba.
- Cada letra certa vale 10 pontos, multiplicados pelo nível. Sobrou tempo ao descobrir a palavra? Cada 5 segundos restantes valem 1 ponto de bônus.
- A IA sugere uma letra por jogada e pode errar. Aceitar uma sugestão errada conta como erro.
- Conferir a sugestão custa 5 pontos (a pontuação nunca fica negativa) e revela se ela está certa ou errada.
- Os 10 melhores resultados ficam no ranking (`data/ranking.txt`) e o recorde fica em `data/recorde.txt`.

## Níveis

| Nível | Tempo por palavra | A IA erra | Palavras | Pontos |
|---|---|---|---|---|
| Fácil | 90 s | 15% | 4 a 9 letras | x1 |
| Médio | 60 s | 30% | 4 a 14 letras | x2 |
| Difícil | 40 s | 45% | 9 letras ou mais | x3 |

## Controles

Tela inicial:

- Letras e números: digitar o nome (`BACKSPACE` apaga)
- Setas esquerda/direita: escolher o nível
- `ENTER`: começar a jogar
- `TAB`: ver o ranking
- `ESC`: sair

Durante o jogo:

- `A` a `Z`: chutar uma letra
- `ENTER`: aceitar a sugestão da IA (ou ir para a próxima palavra)
- `TAB`: conferir a sugestão da IA
- `ESC`: sair

Depois da vitória ou da derrota:

- `R`: jogar de novo, `M`: voltar ao menu, `TAB`: ver o ranking

## Como executar o projeto

```bash
git clone LINK_DO_REPOSITORIO
cd Jogo-da-forca
pip install -r requirements.txt
python main.py
```

## Como executar os testes

```bash
python -m pytest
```

## Status da entrega atual

Já funciona: tela inicial com nome e escolha de nível, três níveis com cronômetro, sugestão da IA (aceitar ou conferir), boneco desenhado a cada erro, pontuação com bônus de tempo, vitória, derrota, ranking e recorde salvos, 56 palavras e visual renovado.

Ainda não feito (melhoria prevista na proposta): sons de acerto e erro.
