# ============================================================
# VERÍDIA: PROTOCOLO ZERO
# FASE 03 - TOPOLOGIA DA REDE
# Narrativa + integração com o puzzle existente
# ============================================================

default phase_03_seal_recovered = False

label phase_03_intro:

    # Inicializa os dados da fase antes da narrativa/puzzle.
    $ phase03_initialize()
    $ phase_03_seal_recovered = False

    scene expression Transform(
        "images/backgrounds/laboratorio_iris.png",
        size=(config.screen_width, config.screen_height)
    )

    # 1 - Apresentação pela Dra. L
    show dr_l neutral at dr_l_left
    dr_l "Analista, quero apresentar alguém que vai ajudar você na próxima investigação."

    dr_l "Esta é Iris, nossa especialista em análise de redes e estruturas de dados."

    # 2 - Iris se apresenta
    hide dr_l
    show iris happy at iris_center
    with dissolve

    iris "Oi! Finalmente alguém novo por aqui! Já estava ficando cansada de conversar só com máquinas. Prazer em conhecer você!"

    # 3
    hide iris
    show protagonist neutral at protagonist_left
    protagonist "Prazer, Iris. A Dra. L comentou que você precisava da minha ajuda."

    # 4 - Apresentação do problema
    hide protagonist
    show iris neutral at iris_right

    iris "Isso mesmo! Temos uma rede de comunicação que apresentou um comportamento estranho."

    iris "São oito nós conectados, mas ainda não conseguimos entender completamente como as informações estão circulando."

    # 5
    hide iris
    show protagonist concerned at protagonist_left
    protagonist "E o que exatamente precisamos descobrir?"

    # 6 - Problema
    hide protagonist
    show iris concerned at iris_right

    iris "Precisamos analisar todas as conexões e identificar como chegar ao nó de destino. O problema é que investigar essas relações manualmente pode nos fazer perder informações importantes."

    # 7 - Apresenta BFS e DFS
    show iris happy at iris_right

    iris "Mas tenho uma ideia! Vamos usar dois algoritmos de busca em grafos: BFS e DFS."

    iris "Primeiro, você vai explorar a rede em largura, utilizando uma fila. Depois, vamos percorrê-la em profundidade, utilizando uma pilha."

    # 8
    hide iris
    show protagonist concerned at protagonist_left
    protagonist "Entendi. Primeiro identificamos o caminho mais curto e depois exploramos as demais conexões?"

    # 9 - Regras
    hide protagonist
    show iris neutral at iris_right
    iris "Exatamente! Só não esqueça das regras: na BFS, respeite a ordem da fila. Na DFS, siga até onde conseguir e deixe o retrocesso acontecer quando não houver mais vizinhos disponíveis. Vamos nessa?"

    hide iris
    with dissolve

    # O screen deve retornar quando o puzzle estiver concluído.
    call screen phase03_challenge

    jump phase_03_conclusion


# ============================================================
# CONCLUSÃO DA FASE 03
# ============================================================

label phase_03_conclusion:

    scene expression Transform(
        "images/backgrounds/laboratorio_iris.png",
        size=(config.screen_width, config.screen_height)
    )

    # 10 - Jogador conclui o puzzle
    show protagonist happy at protagonist_left
    with dissolve

    protagonist "Consegui! Todos os nós foram visitados e encontramos o caminho até o destino."

    # 11 - Parabeniza
    hide protagonist
    show iris happy at iris_center
    iris "Mandou muito bem! Você conseguiu executar as duas buscas e mapear toda a estrutura da rede. Agora temos uma visão muito melhor de como esses sistemas estão conectados."

    # 12 - Encerramento
    show iris neutral

    iris "Ótimo trabalho! Vou guardar esses resultados para a próxima etapa. E olha... acho que estamos começando a chegar perto de alguma coisa interessante!"

    $ phase_03_seal_recovered = True

    hide iris
    with dissolve

    jump phase_04_intro
