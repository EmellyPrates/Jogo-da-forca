# Código-fonte (`src`)

Esta pasta contém os módulos principais do jogo.

## Arquivos

- `jogo.py`: loop principal, estado da partida, eventos de teclado e regras de interação.
- `funcoes.py`: funções de regra e lógica, sem Pygame (testadas em `tests/`).
- `desenho.py`: elementos visuais reutilizáveis (fundo, painéis, robô da IA, forca, teclado, palavra).
- `telas.py`: monta cada tela do jogo (menu, partida, fim de partida e ranking).
- `dados.py`: leitura e gravação de dados (palavras, recorde e ranking).
- `config.py`: constantes globais (tela, cores, níveis, regras, caminhos, FPS).
- `sprites.py`: recorte de spritesheet do template (não usado no momento).

## Dica de evolução

Quando o projeto crescer, mantenha módulos pequenos e separados por responsabilidade.
