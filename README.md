# VERÍDIA: PROTOCOLO ZERO

![Capa de VERÍDIA: PROTOCOLO ZERO](VeridiasProtocolZero/cover_veridia.png)

🎮 **Jogue agora:** [VERÍDIA: PROTOCOLO ZERO no itch.io](https://douglas-some-dev.itch.io/veridia-protocolo-zero)

🎬 **Trailer / vídeo de apresentação:** [Assistir no YouTube](https://youtu.be/ITHhGIworN0)

**VERÍDIA: PROTOCOLO ZERO** é um jogo de investigação em formato de visual novel, desenvolvido com **Ren'Py**. O jogador acompanha uma investigação em um ambiente tecnológico e resolve desafios relacionados a conceitos de estruturas de dados e algoritmos para avançar na narrativa.

## Sobre o jogo

A história é dividida em cinco fases, cada uma apresentando um desafio. Ao concluir os desafios, o jogador recupera selos que fazem parte da progressão da investigação.

- **Fase 1 — O Arquivo Embaralhado:** algoritmos de ordenação e análise de métricas.
- **Fase 2 — A Central de Triagem:** Queue (FIFO), Stack (LIFO) e Linked List.
- **Fase 3 — Topologia da Rede:** busca em largura (BFS) e busca em profundidade (DFS).
- **Fase 4 — O Cofre dos Estados:** árvore de busca e balanceamento AVL, incluindo rotações e busca.
- **Fase 5 — Auditoria Final:** etapa final da investigação e encerramento da história.

As fases contam com um botão **Resolvedor** para executar automaticamente a solução do desafio, permitindo testar o fluxo e avançar sem resolver manualmente. A resolução manual continua disponível.

## Capturas de tela

Confira algumas telas de **VERÍDIA: PROTOCOLO ZERO**:

![Captura de tela 1](viridia-s-vote/VeridiasProtocolZero/captura_de_tela/captura_1.png)

![Captura de tela 2](viridia-s-vote/VeridiasProtocolZero/captura_de_tela/captura_2.png)

![Captura de tela 3](viridia-s-vote/VeridiasProtocolZero/captura_de_tela/captura_3.png)

![Captura de tela 4](viridia-s-vote/VeridiasProtocolZero/captura_de_tela/captura_4.png)

## Requisitos

- Ren'Py SDK compatível com a versão usada no projeto.
- Python 3 para executar os testes externos.
- `pytest` instalado no ambiente Python de testes.

> Consulte a versão do Ren'Py utilizada pelo projeto e prefira a mesma versão para evitar incompatibilidades.

## Como executar o jogo

1. Baixe e instale o [Ren'Py SDK](https://www.renpy.org/).
2. Extraia ou clone o repositório do projeto para uma pasta local.
3. Abra o Ren'Py Launcher.
4. Clique em **Preferences** e, se necessário, configure a pasta onde o projeto está localizado.
5. Selecione **VERÍDIA: PROTOCOLO ZERO** na lista de projetos.
6. Clique em **Launch Project** para iniciar o jogo.

## Como executar os testes

Os testes são executados externamente ao jogo com `pytest`. Eles validam estruturas, lógica e comportamento das fases sem alterar os arquivos da pasta `game/`.

### 1. Entrar na pasta do projeto

```bash
cd /caminho/para/VeridiasProtocolZero
```

### 2. Criar e ativar um ambiente virtual (recomendado)

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Instalar dependências de teste

```bash
python -m pip install pytest
```

Caso o projeto tenha um arquivo `requirements-dev.txt`, também é possível instalar as dependências por ele:

```bash
python -m pip install -r requirements-dev.txt
```

### 4. Executar todos os testes

Na raiz do projeto:

```bash
python -m pytest -v
```

Para executar um conjunto específico de testes, por exemplo, os testes de uma fase:

```bash
python -m pytest tests/phase_01 -v
```

Adapte o caminho ao diretório de testes que deseja executar.

## Estrutura geral

```text
VeridiasProtocolZero/
├── game/              # Scripts Ren'Py, telas, história, lógica, dados e assets
├── tests/             # Testes externos com pytest
├── .venv/             # Ambiente virtual local (não versionar)
└── README.md           # Documentação do projeto
```

A estrutura exata pode variar conforme os arquivos e assets presentes no projeto.

## Observações sobre os testes

- Os testes externos não devem modificar arquivos dentro de `game/`.
- Execute os testes a partir da raiz do projeto para que os caminhos relativos sejam resolvidos corretamente.
- Se algum teste falhar, consulte a saída do pytest para identificar o módulo, fase e comportamento esperado.
- Os testes automatizados não substituem a validação visual e narrativa dentro do Ren'Py; recomenda-se executar o jogo e testar manualmente as transições, telas, diálogos, desafios, resolvedores e recuperação dos selos.

## Tecnologias

- **Ren'Py** — engine para visual novels.
- **Python** — lógica dos desafios e estruturas utilizadas pelo jogo.
- **pytest** — testes automatizados externos.

## Projeto

Projeto educacional e investigativo que combina narrativa interativa com desafios de algoritmos e estruturas de dados.
