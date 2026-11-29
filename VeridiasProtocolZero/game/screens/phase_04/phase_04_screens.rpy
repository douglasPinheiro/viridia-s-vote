# ============================================================
# FASE 04 — O COFRE DOS ESTADOS
# Interface conectada à lógica de gameplay
# ============================================================

init -2:
    define f04_cyan = "#50E5F2"
    define f04_blue = "#0B1924"
    define f04_panel = "#102532"
    define f04_white = "#E6F4F8"
    define f04_gray = "#91ABB7"
    define f04_green = "#63E68B"
    define f04_orange = "#F3B45B"
    define f04_red = "#FF6262"

init -2:
    style f04_button:
        background Solid("#123342")
        hover_background Solid("#1D5063")
        insensitive_background Solid("#172A35")
        padding (14, 10)
        xminimum 150
        yminimum 52

    style f04_button_text:
        color f04_white
        hover_color f04_cyan
        insensitive_color "#607783"
        size 17
        bold True
        text_align 0.5

    style f04_panel:
        background Solid("#0D202C")
        padding (16, 14)

screen phase04_challenge():
    tag phase_04
    default search_value = ""

    $ nodes = phase04_tree.visual_nodes() if phase04_tree is not None else []
    $ progress = phase04_progress
    $ total_states = phase04_total_states
    $ current_state = phase04_states[progress] if progress < total_states else None
    $ tree_height = phase04_get_tree_height()
    $ node_count = phase04_get_node_count()
    $ root_balance = phase04_get_root_balance()
    $ is_balanced = phase04_is_balanced()
    $ search_path = phase04_search_result["path"] if phase04_search_result else []
    $ tree_area_width = 700
    $ tree_node_width = 100
    $ tree_node_height = 90
    $ tree_vertical_step = 118
    $ rotation_pending = phase04_rotation_required

    add Solid("#07121B")

    # HEADER
    frame:
        background Solid("#0D202C")
        xfill True
        ysize 100
        ypos 0
        padding (30, 15)
        hbox:
            spacing 30
            yalign 0.5
            vbox:
                text "VERÍDIA //":
                    color f04_cyan
                    size 30
                    bold True
                text "PROTOCOLO ZERO":
                    color f04_white
                    size 18
            vbox:
                spacing 5
                text "FASE 04":
                    color f04_cyan
                    size 22
                    bold True
                text "O COFRE DOS ESTADOS":
                    color f04_white
                    size 26
                    bold True
            text "ESTRUTURA AVL // INSERÇÃO • BUSCA • BALANCEAMENTO":
                color f04_gray
                size 18
                yalign 0.5

    # CONTENT: explicit column widths prevent the right actions panel
    # from being pushed off-screen by the central xfill container.
    hbox:
        xpos 20
        ypos 120
        xsize config.screen_width - 40
        ysize config.screen_height - 270
        spacing 16

        # LEFT COLUMN
        vbox:
            xsize 230
            spacing 12

            frame:
                style "f04_panel"
                xfill True
                vbox:
                    spacing 8
                    text "◉ OBJETIVO DA FASE":
                        color f04_cyan
                        size 21
                        bold True
                    text "Construir uma árvore AVL inserindo 7 estados. A cada inserção, observe a estrutura e seu balanceamento.":
                        color f04_white
                        size 18

            frame:
                style "f04_panel"
                xfill True
                vbox:
                    spacing 8
                    text "▣ PROGRESSO":
                        color f04_cyan
                        size 21
                        bold True
                    bar:
                        value progress
                        range total_states
                        xfill True
                        ysize 18
                    text "[progress]/[total_states] estados inseridos":
                        color f04_cyan
                        size 20
                        bold True

        # CENTRAL TREE PANEL
        vbox:
            xsize 930
            spacing 12

            frame:
                background Solid("#091923")
                xfill True
                ysize 590
                padding (18, 15)
                vbox:
                    spacing 10
                    text "⌘ ÁRVORE AVL":
                        color f04_cyan
                        size 25
                        bold True
                    fixed:
                        xsize tree_area_width
                        ysize 505
                        if not nodes:
                            vbox:
                                align (0.5, 0.5)
                                spacing 6
                                text "ÁRVORE VAZIA":
                                    color f04_cyan
                                    size 28
                                    bold True
                                    xalign 0.5
                                text "Aguardando inserção do primeiro estado":
                                    color f04_gray
                                    size 18
                                    xalign 0.5
                        else:
                            # Draw elbow connectors first, then the node cards.
                            for node in nodes:
                                if node["parent"] is not None:
                                    $ parent_node = next((item for item in nodes if item["key"] == node["parent"]), None)
                                    if parent_node is not None:
                                        $ parent_x = int(parent_node["x"] * tree_area_width)
                                        $ child_x = int(node["x"] * tree_area_width)
                                        $ parent_y = 20 + parent_node["depth"] * tree_vertical_step + tree_node_height
                                        $ child_y = 20 + node["depth"] * tree_vertical_step
                                        add Solid("#286178") xpos min(parent_x, child_x) ypos parent_y xsize max(2, abs(child_x - parent_x)) ysize 3
                                        add Solid("#286178") xpos child_x ypos parent_y xsize 3 ysize max(3, child_y - parent_y)
                            for node in nodes:
                                frame:
                                    background Solid("#17604A" if node["key"] in search_path else "#103344")
                                    xsize tree_node_width
                                    ysize tree_node_height
                                    xpos int(node["x"] * tree_area_width - tree_node_width / 2)
                                    ypos 20 + node["depth"] * tree_vertical_step
                                    vbox:
                                        align (0.5, 0.5)
                                        spacing 2
                                        text "[node['key']]":
                                            size 26
                                            bold True
                                            color f04_white
                                            xalign 0.5
                                        text "FB: [node['balance']]":
                                            size 16
                                            color f04_cyan
                                            xalign 0.5
                                        text "h: [node['height']]":
                                            size 14
                                            color f04_gray
                                            xalign 0.5

            frame:
                background Solid("#0D202C")
                xfill True
                ysize 130
                padding (18, 12)
                vbox:
                    spacing 8
                    text "⌁ DIAGNÓSTICO":
                        color f04_cyan
                        size 23
                        bold True
                    hbox:
                        spacing 25
                        vbox:
                            text "Altura":
                                color f04_gray
                                size 16
                            text "[tree_height]":
                                color f04_white
                                size 30
                                bold True
                        vbox:
                            text "Nós":
                                color f04_gray
                                size 16
                            text "[node_count]":
                                color f04_white
                                size 30
                                bold True
                        vbox:
                            text "FB da raiz":
                                color f04_gray
                                size 16
                            text "[root_balance]":
                                color f04_white
                                size 30
                                bold True
                        vbox:
                            if is_balanced:
                                text "✓ Balanceada":
                                    color f04_green
                                    size 20
                                    bold True
                            else:
                                text "⚠ Desbalanceada":
                                    color f04_orange
                                    size 20
                                    bold True

        # RIGHT ACTIONS COLUMN
        vbox:
            xsize 280
            spacing 12

            frame:
                style "f04_panel"
                xfill True
                vbox:
                    spacing 8
                    text "▤ PRÓXIMO ESTADO":
                        color f04_cyan
                        size 21
                        bold True
                    frame:
                        background Solid("#103344")
                        xfill True
                        padding (12, 8)
                        if current_state is None:
                            text "CONCLUÍDO":
                                color f04_green
                                size 30
                                bold True
                                xalign 0.5
                        else:
                            text "[current_state]":
                                color f04_cyan
                                size 42
                                bold True
                                xalign 0.5
                    text "Chave do estado a inserir":
                        color f04_gray
                        size 16
                        xalign 0.5

            frame:
                style "f04_panel"
                xfill True
                vbox:
                    spacing 10
                    text "⚙ AÇÕES":
                        color f04_cyan
                        size 21
                        bold True

                    if rotation_pending:
                        text "DESEQUILÍBRIO DETECTADO":
                            color f04_orange
                            size 17
                            bold True
                        text "[phase04_rotation_hint]":
                            color f04_white
                            size 16
                        hbox:
                            spacing 8
                            textbutton "◀ ROT. ESQUERDA":
                                style "f04_button"
                                text_style "f04_button_text"
                                xsize 130
                                action Function(phase04_execute_rotation, "LEFT")
                            textbutton "ROT. DIREITA ▶":
                                style "f04_button"
                                text_style "f04_button_text"
                                xsize 130
                                action Function(phase04_execute_rotation, "RIGHT")
                    elif progress < total_states:
                        if progress == 0:
                            text "A árvore está vazia. O primeiro estado será a raiz.":
                                color f04_gray
                                size 16
                            textbutton "INSERIR NA RAIZ":
                                style "f04_button"
                                text_style "f04_button_text"
                                xfill True
                                action Function(phase04_insert_choice, "ROOT")
                        else:
                            $ insertion_parent, insertion_side = phase04_get_insertion_parent_and_side(current_state)
                            text "Estado [current_state] • comparando com [insertion_parent]":
                                color f04_gray
                                size 16
                            text "Escolha onde inserir:":
                                color f04_white
                                size 17
                            hbox:
                                spacing 8
                                button:
                                    style "f04_button"
                                    xsize 140
                                    action Function(phase04_insert_choice, "LEFT")
                                    text "◀ ESQUERDA":
                                        color f04_white
                                        size 15
                                        bold True
                                        xalign 0.5
                                button:
                                    style "f04_button"
                                    xsize 140
                                    action Function(phase04_insert_choice, "RIGHT")
                                    text "DIREITA ▶":
                                        color f04_white
                                        size 15
                                        bold True
                                        xalign 0.5

                    else:
                        text "INSERÇÃO CONCLUÍDA":
                            color f04_green
                            size 17
                            bold True

                        text "Selecione uma chave para pesquisar. O caminho visitado será destacado na árvore.":
                            color f04_gray
                            size 15

                        if not phase04_search_result:
                            textbutton "BUSCAR ESTADO 70":
                                style "f04_button"
                                text_style "f04_button_text"
                                xfill True
                                action Function(phase04_search_state, 70)
                        elif phase04_search_result.get("found", False):
                            text "Busca concluída com sucesso!":
                                color f04_green
                                size 16
                                bold True
                            textbutton "AVANÇAR":
                                style "f04_button"
                                text_style "f04_button_text"
                                xfill True
                                action Return()
                        else:
                            textbutton "TENTAR BUSCA NOVAMENTE":
                                style "f04_button"
                                text_style "f04_button_text"
                                xfill True
                                action Function(phase04_search_state, 70)

                    textbutton "RESOLVEDOR // SOLUÇÃO AUTOMÁTICA":
                        style "f04_button"
                        text_style "f04_button_text"
                        xfill True
                        action Function(phase04_resolver)

                    textbutton "REINICIAR DESAFIO":
                        style "f04_button"
                        text_style "f04_button_text"
                        xfill True
                        action Function(phase04_reset_challenge)

                    null height 6
                    text "ROTAÇÕES AVL":
                        color f04_gray
                        size 18
                        bold True
                    if rotation_pending:
                        text "O próximo estado está bloqueado até que a rotação seja aplicada.":
                            color f04_orange
                            size 15
                    else:
                        text "Inserção liberada somente quando a árvore estiver balanceada.":
                            color f04_gray
                            size 15

    # BOTTOM MESSAGE / FEEDBACK
    frame:
        background Solid("#0D202C")
        xpos 0.15
        ypos config.screen_height - 135
        xsize config.screen_width * 0.70
        ysize 110
        padding (14, 12)
        vbox:
            spacing 5
            text "SISTEMA // [phase04_feedback]":
                color f04_cyan
                size 18
                bold True
            text "[phase04_message]":
                color f04_white
                size 20
