# ============================================================
# VERÍDIA: PROTOCOLO ZERO
# FASE 05 — AUDITORIA FINAL
# ============================================================

default phase_05_q1_done = False
default phase_05_q2_done = False
default phase_05_q3_done = False
default phase_05_q4_done = False
default phase_05_seal_recovered = False


# Tela de mensagens do sistema: painel escuro para destacar textos do background.
screen phase_05_system_message(message):
    modal True

    add Solid("#00000066")

    frame:
        align (0.5, 0.5)
        background Solid("#06131FEF")
        padding (50, 35)
        xmaximum 1000

        vbox:
            spacing 18
            text message:
                xalign 0.5
                text_align 0.5
                color "#DCEEFF"
                size 30
                line_spacing 8

    textbutton "CONTINUAR ▸":
        align (0.5, 0.88)
        action Return()
        text_color "#00D9FF"
        text_hover_color "#FFFFFF"
        text_size 24

label phase_05_intro:

    $ phase_05_q1_done = False
    $ phase_05_q2_done = False
    $ phase_05_q3_done = False
    $ phase_05_q4_done = False
    $ phase_05_seal_recovered = False

    scene expression Transform(
        "images/backgrounds/central_investigacao.png",
        size=(config.screen_width, config.screen_height)
    )
    with fade

    pause 0.8

    show dr_l concerned at dr_l_left
    with dissolve

    dr_l "Os quatro módulos de investigação foram concluídos. Os registros, a cadeia de custódia, as conexões e os estados foram reconstruídos."
    dr_l "Mas o Centro de Validação encontrou uma última pendência: precisamos confirmar a consistência da trilha de auditoria."

    hide dr_l
    show protagonist serious at protagonist_right
    with dissolve

    protagonist "Então ainda não podemos emitir o relatório final?"

    hide protagonist
    show dr_l serious at dr_l_left

    dr_l "Ainda não. Precisamos demonstrar que os procedimentos utilizados em cada etapa estavam corretos."

    hide dr_l
    show augusto neutral at augusto_right
    with dissolve

    augusto "Não basta que os resultados pareçam corretos. Precisamos confirmar como chegamos até eles."

    hide protagonist
    show dr_l neutral at dr_l_left

    dr_l "Uma última verificação. Quatro perguntas. Uma para cada etapa da investigação."

    dr_l "Se as respostas estiverem corretas, a auditoria será validada e o último selo poderá ser recuperado."

    hide dr_l
    hide augusto
    with dissolve

    # --------------------------------------------------------
    # PERGUNTA 1 — FASE 1 — DRA. L
    # --------------------------------------------------------

    show dr_l serious at dr_l_left
    with dissolve

    dr_l "Vamos começar pelos registros. Qual foi o critério utilizado para organizá-los?"

    while not phase_05_q1_done:
        menu:
            "A) Apenas pelo horário de registro.":
                dr_l "O horário sozinho não considera todos os critérios definidos para a organização. Tente novamente."

            "B) Por zona, depois seção e, em caso de empate, horário.":
                dr_l "Correto. A chave composta considera zona, seção e horário, garantindo uma ordenação consistente."
                $ phase_05_q1_done = True

            "C) Pelo identificador numérico do registro.":
                dr_l "O identificador não corresponde ao critério definido. Revise a chave de ordenação."

            "D) Pela ordem em que os registros foram recebidos.":
                dr_l "A ordem de chegada não garante a sequência necessária. Tente novamente."

    hide dr_l
    with dissolve


    # --------------------------------------------------------
    # PERGUNTA 2 — FASE 2 — PEDRO
    # --------------------------------------------------------

    show pedro neutral at pedro_left
    with dissolve

    pedro "Na Central de Triagem, algumas solicitações precisavam ser processadas na mesma ordem em que chegaram. Qual estrutura garante esse comportamento?"

    while not phase_05_q2_done:
        menu:
            "A) Pilha, seguindo LIFO.":
                pedro "A pilha remove primeiro o elemento mais recente. Não é o comportamento que precisamos."

            "B) Árvore AVL.":
                pedro "Uma AVL é útil para buscas eficientes, mas não garante esse fluxo de processamento."

            "C) Fila, seguindo FIFO.":
                pedro "Isso mesmo! A primeira solicitação inserida é a primeira a ser processada."
                $ phase_05_q2_done = True

            "D) Grafo direcionado.":
                pedro "O grafo representa conexões. Para esse fluxo, precisamos de uma estrutura que preserve a ordem de chegada."

    hide pedro
    with dissolve


    # --------------------------------------------------------
    # PERGUNTA 3 — FASE 3 — IRIS
    # --------------------------------------------------------

    show iris neutral at iris_left
    with dissolve

    iris "No mapa das seções, utilizamos um grafo para representar os locais e suas relações. O que representam os vértices e as arestas?"

    while not phase_05_q3_done:
        menu:
            "A) Vértices são horários e arestas são registros.":
                iris "Esses elementos não representam a topologia dos locais. Pense nos pontos e nas conexões do mapa."

            "B) Vértices são locais e arestas são conexões entre eles.":
                iris "Exatamente! Os vértices representam os locais e as arestas mostram como eles estão conectados."
                $ phase_05_q3_done = True

            "C) Vértices são algoritmos e arestas são resultados.":
                iris "Não é essa a representação utilizada. Revise o significado dos elementos de um grafo."

            "D) Vértices são estados e arestas são balanceamentos.":
                iris "Essa descrição não corresponde ao mapa de conexões. Tente novamente."

    hide iris
    with dissolve


    # --------------------------------------------------------
    # PERGUNTA 4 — FASE 4 — AUGUSTO
    # --------------------------------------------------------

    show augusto neutral at augusto_left
    with dissolve

    augusto "Você reorganizou os estados e manteve a árvore equilibrada. Qual era o objetivo de utilizar uma árvore AVL?"

    while not phase_05_q4_done:
        menu:
            "A) Armazenar estados sem permitir buscas.":
                augusto "Uma estrutura de busca precisa permitir localizar informações. Essa não era a finalidade."

            "B) Garantir que todos os estados fossem visitados apenas em ordem numérica.":
                augusto "A ordenação não era o objetivo principal. Considere a eficiência das buscas e o controle dos estados."

            "C) Permitir buscas eficientes e controlar os estados já analisados.":
                augusto "Correto. A AVL mantém a árvore balanceada, favorece buscas eficientes e ajuda a identificar estados já analisados."
                $ phase_05_q4_done = True

            "D) Substituir todas as conexões do grafo por uma lista.":
                augusto "A AVL não substitui o grafo. Ela foi utilizada para indexar e localizar estados."

    hide augusto
    with dissolve


    # --------------------------------------------------------
    # RECUPERAÇÃO DO 5º SELO
    # --------------------------------------------------------

    scene expression Transform(
        "images/backgrounds/central_investigacao.png",
        size=(config.screen_width, config.screen_height)
    )
    with fade

    pause 0.5

    show dr_l happy at dr_l_left
    with dissolve

    dr_l "As quatro verificações foram concluídas. Os critérios de ordenação, processamento, conectividade e indexação foram confirmados."

    hide dr_l
    show pedro happy at pedro_right
    with dissolve

    pedro "O fluxo de solicitações está consistente. Não encontramos divergências na ordem de processamento."

    hide pedro
    show iris happy at iris_right
    with dissolve

    iris "As conexões reconstruídas também correspondem às evidências. O mapa está consistente."

    hide iris
    show augusto neutral at augusto_right
    with dissolve

    augusto "E os estados foram verificados. Não há inconsistências na estrutura de indexação."

    hide augusto
    show protagonist concerned at protagonist_right
    with dissolve

    protagonist "Então... a trilha de auditoria está completa?"

    hide protagonist
    show dr_l happy at dr_l_left
    with dissolve

    dr_l "Sim. Todas as verificações foram concluídas."

    $ phase_05_seal_recovered = True

    hide dr_l
    with dissolve

    call screen phase_05_system_message(
        "CENTRO DE VALIDAÇÃO — VERÍDIA\n\n" +
        "AUDITORIA FINAL CONCLUÍDA\n\n" +
        "SELO 01 — RECUPERADO\n" +
        "SELO 02 — RECUPERADO\n" +
        "SELO 03 — RECUPERADO\n" +
        "SELO 04 — RECUPERADO\n" +
        "SELO 05 — RECUPERADO\n\n" +
        "COFRE DE VERIFICAÇÃO — DESBLOQUEADO\n" +
        "CASO VERÍDIA — CONCLUÍDO"
    )


    # --------------------------------------------------------
    # ENCERRAMENTO
    # --------------------------------------------------------

    show augusto neutral at augusto_left
    with dissolve

    augusto "Você não chegou aqui porque recebeu uma resposta."

    hide augusto
    show protagonist happy at protagonist_right
    with dissolve

    protagonist "Cheguei porque consegui reconstruir o caminho."

    hide protagonist
    show dr_l neutral at dr_l_left
    with dissolve

    dr_l "A trilha de auditoria foi recuperada. Verídia pode finalmente ter seu resultado validado."

    hide dr_l
    show augusto neutral at augusto_left
    with dissolve

    augusto "Encontramos uma solução porque conseguimos demonstrar que ela respeita as regras."

    hide augusto
    show protagonist serious at protagonist_center
    with dissolve

    protagonist "Auditoria concluída."

    hide protagonist
    with dissolve

    scene black
    with fade

    call screen phase_05_system_message(
        "VERÍDIA: PROTOCOLO ZERO\n\n" +
        "CASO ENCERRADO\n\n" +
        "5/5 SELOS RECUPERADOS\n" +
        "AUDITORIA RECONSTRUÍDA\n" +
        "CONSISTÊNCIA VALIDADA\n" +
        "INVESTIGAÇÃO CONCLUÍDA\n\n" +
        "FIM"
    )

    return
