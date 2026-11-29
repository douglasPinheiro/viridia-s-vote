# ============================================================
# FASE 03 - TELAS
# O MAPA DAS SEÇÕES
# ============================================================


init python:

    import math


    # ========================================================
    # CORES DOS NÓS
    # ========================================================

    def phase03_screen_node_color(node):

        state = phase03_node_states.get(
            node,
            "normal"
        )

        if state == "current":
            return "#00E5FF"

        if state == "queued":
            return "#FFB347"

        if state == "visited":
            return "#54758D"

        if state == "path":
            return "#39FF88"

        return "#202C3B"


    # ========================================================
    # CORES DAS ARESTAS
    # ========================================================

    def phase03_screen_edge_color(a, b):

        state = phase03_get_edge_state(a, b)

        if state == "path":
            return "#39FF88"

        if state == "explored":
            return "#00D8FF"

        return "#45576B"


    # ========================================================
    # GEOMETRIA DAS ARESTAS
    # ========================================================

    def phase03_screen_edge_geometry(
        a,
        b,
        map_width,
        map_height
    ):

        na = PHASE03_NODES[a]
        nb = PHASE03_NODES[b]

        x1 = float(na["x"]) * float(map_width)
        y1 = float(na["y"]) * float(map_height)

        x2 = float(nb["x"]) * float(map_width)
        y2 = float(nb["y"]) * float(map_height)

        dx = x2 - x1
        dy = y2 - y1

        length = math.sqrt(
            dx * dx + dy * dy
        )

        angle = math.degrees(
            math.atan2(dy, dx)
        )

        midpoint_x = (x1 + x2) / 2.0
        midpoint_y = (y1 + y2) / 2.0

        length = max(
            1.0,
            min(length, 1500.0)
        )

        return (
            int(midpoint_x),
            int(midpoint_y),
            int(length),
            float(angle)
        )


    # ========================================================
    # AÇÃO DOS NÓS
    # ========================================================

    def phase03_screen_node_action(node):

        phase03_ui_choose_node(node)


# ============================================================
# ESTILOS
# ============================================================


style phase03_title:
    size 32
    color "#00E5FF"
    bold True


style phase03_subtitle:
    size 20
    color "#7D9DB8"


style phase03_label:
    size 18
    color "#00E5FF"
    bold True


style phase03_text:
    size 17
    color "#D6E4F0"


style phase03_small:
    size 14
    color "#8FA9BF"


style phase03_node_letter:
    size 26
    bold True
    color "#FFFFFF"


style phase03_node_name:
    size 12
    color "#D6E4F0"


# ============================================================
# VÉRTICE DO GRAFO
# ============================================================


screen phase03_graph_node(node):

    $ node_data = PHASE03_NODES[node]
    $ node_color = phase03_screen_node_color(node)

    $ node_x = int(node_data["x"] * 1120)
    $ node_y = int(node_data["y"] * 630)

    fixed:

        xpos node_x - 37
        ypos node_y - 37

        xsize 74
        ysize 74

        button:

            xsize 74
            ysize 74

            background Solid(node_color)
            hover_background Solid("#263F55")
            insensitive_background Solid(node_color)

            action Function(
                phase03_screen_node_action,
                node
            )

            sensitive (
                (
                    phase03_current_algorithm == "BFS"
                    and not phase03_bfs_completed
                )
                or
                (
                    phase03_current_algorithm == "DFS"
                    and phase03_dfs_started
                    and not phase03_dfs_completed
                )
            )

            has vbox

            spacing 2
            xalign 0.5
            yalign 0.5

            text node:
                style "phase03_node_letter"
                xalign 0.5

            text node_data["name"]:
                style "phase03_node_name"
                xalign 0.5
                text_align 0.5


# ============================================================
# MAPA DO GRAFO
# ============================================================


screen phase03_graph_map():

    fixed:

        xsize 1120
        ysize 630

        # ----------------------------------------------------
        # ARESTAS
        # ----------------------------------------------------

        for edge in PHASE03_EDGES:

            $ a = edge[0]
            $ b = edge[1]

            $ geometry = phase03_screen_edge_geometry(
                a,
                b,
                1120,
                630
            )

            $ midpoint_x = geometry[0]
            $ midpoint_y = geometry[1]
            $ edge_length = geometry[2]
            $ edge_angle = geometry[3]

            $ edge_color = phase03_screen_edge_color(a, b)

            add Solid(edge_color):

                xpos midpoint_x
                ypos midpoint_y

                xsize edge_length
                ysize 4

                anchor (0.5, 0.5)

                rotate edge_angle
                rotate_pad False


        # ----------------------------------------------------
        # VÉRTICES
        # ----------------------------------------------------

        for node in PHASE03_NODES:

            use phase03_graph_node(node)


# ============================================================
# PAINEL DA FILA
# ============================================================


screen phase03_queue_panel():

    frame:

        background Solid("#101A26")
        padding (18, 16)

        vbox:

            spacing 12

            text "FILA // FIFO":
                style "phase03_label"

            if phase03_bfs_queue.is_empty():

                text "FILA VAZIA":
                    style "phase03_small"

            else:

                hbox:

                    spacing 8

                    for node in phase03_bfs_queue.to_list():

                        frame:

                            background Solid(
                                "#00D8FF"
                                if node == phase03_bfs_queue.peek()
                                else "#243A50"
                            )

                            padding (12, 8)

                            text node:
                                style "phase03_node_letter"
                                size 22

            text "PRÓXIMO NÓ":
                style "phase03_small"

            if phase03_bfs_queue.peek() is not None:

                text phase03_bfs_queue.peek():
                    style "phase03_title"
                    size 24

            else:

                text "--":
                    style "phase03_small"


# ============================================================
# PAINEL DA PILHA
# ============================================================


screen phase03_stack_panel():

    frame:

        background Solid("#101A26")
        padding (18, 16)

        vbox:

            spacing 12

            text "PILHA // LIFO":
                style "phase03_label"

            if phase03_dfs_stack.is_empty():

                text "PILHA VAZIA":
                    style "phase03_small"

            else:

                for node in reversed(
                    phase03_dfs_stack.to_list()
                ):

                    frame:

                        background Solid(
                            "#00D8FF"
                            if node == phase03_dfs_stack.peek()
                            else "#243A50"
                        )

                        padding (12, 8)

                        text node:
                            style "phase03_node_letter"
                            size 22

            text "TOPO":
                style "phase03_small"

            if phase03_dfs_stack.peek() is not None:

                text phase03_dfs_stack.peek():
                    style "phase03_title"
                    size 24

            else:

                text "--":
                    style "phase03_small"


# ============================================================
# NÓS VISITADOS
# ============================================================


screen phase03_visited_panel():

    frame:

        background Solid("#101A26")
        padding (18, 16)

        vbox:

            spacing 10

            text "NÓS VISITADOS":
                style "phase03_label"

            if phase03_current_algorithm == "BFS":

                grid 4 2:

                    spacing 8

                    for node in phase03_bfs_visited:

                        frame:

                            background Solid("#243A50")
                            padding (8, 6)

                            text node:
                                style "phase03_node_letter"
                                size 18

            else:

                grid 4 2:

                    spacing 8

                    for node in phase03_dfs_visited:

                        frame:

                            background Solid("#243A50")
                            padding (8, 6)

                            text node:
                                style "phase03_node_letter"
                                size 18


# ============================================================
# RESULTADO DA BFS
# ============================================================


screen phase03_bfs_result_panel():

    frame:

        background Solid("#101A26")
        padding (18, 16)

        vbox:

            spacing 10

            text "RESULTADO // BFS":
                style "phase03_label"

            if phase03_bfs_completed:

                text "CAMINHO MAIS CURTO":
                    style "phase03_small"

                hbox:

                    spacing 8

                    for node in phase03_bfs_path:

                        frame:

                            background Solid("#155C3D")
                            padding (10, 6)

                            text node:
                                style "phase03_node_letter"
                                size 20

                text "DISTÂNCIA: %s ARESTAS" % (
                    len(phase03_bfs_path) - 1
                ):
                    style "phase03_text"

            else:

                text "AGUARDANDO CONCLUSÃO":
                    style "phase03_small"


# ============================================================
# ALGORITMO ATIVO
# ============================================================


screen phase03_algorithm_panel():

    frame:

        background Solid("#101A26")
        padding (18, 16)

        vbox:

            spacing 10

            text "ALGORITMO ATIVO":
                style "phase03_label"

            if phase03_current_algorithm == "BFS":

                text "BUSCA EM LARGURA (BFS)":
                    style "phase03_text"

                text "ESTRUTURA: FILA":
                    style "phase03_small"

                text "REGRA: FIFO":
                    style "phase03_small"

            else:

                text "BUSCA EM PROFUNDIDADE (DFS)":
                    style "phase03_text"

                text "ESTRUTURA: PILHA":
                    style "phase03_small"

                text "REGRA: LIFO":
                    style "phase03_small"


# ============================================================
# FEEDBACK / DICAS / ERROS
# ============================================================


screen phase03_feedback_panel():

    frame:

        background Solid("#122333")
        padding (20, 12)

        text phase03_feedback:
            style "phase03_text"


# ============================================================
# CONSOLE DE COMANDOS
# ============================================================


screen phase03_console():

    frame:

        background Solid("#0B1118")
        padding (20, 18)

        vbox:

            spacing 12

            text "CONSOLE DE COMANDOS":
                style "phase03_label"

            hbox:

                spacing 15

                # ------------------------------------------------
                # INICIAR DFS
                # ------------------------------------------------

                if phase03_bfs_completed and not phase03_dfs_started:

                    textbutton "INICIAR DFS":

                        action Function(
                            phase03_ui_start_dfs
                        )

                        background Solid("#17435C")
                        hover_background Solid("#226C91")


                # ------------------------------------------------
                # DFS ATIVA
                # ------------------------------------------------

                elif phase03_dfs_started:

                    text "DFS ATIVA":
                        style "phase03_label"


                # ------------------------------------------------
                # DICA
                # ------------------------------------------------

                textbutton "DICA":

                    action Function(
                        phase03_ui_show_hint
                    )

                    background Solid("#243A50")
                    hover_background Solid("#345A78")


                # ------------------------------------------------
                # RESOLVEDOR AUTOMÁTICO
                # ------------------------------------------------

                if not phase03_completed:

                    textbutton "RESOLVEDOR":

                        action Function(
                            phase03_resolver
                        )

                        background Solid("#155C3D")
                        hover_background Solid("#238954")


                # ------------------------------------------------
                # REINICIAR
                # ------------------------------------------------

                textbutton "REINICIAR FASE":

                    action Function(
                        phase03_ui_restart
                    )

                    background Solid("#442C37")
                    hover_background Solid("#75404E")


# ============================================================
# TELA PRINCIPAL
# ============================================================


screen phase03_challenge():

    modal True
    tag phase03

    add Solid("#080E15")


    # ========================================================
    # CABEÇALHO
    # ========================================================

    frame:

        xpos 30
        ypos 25

        xsize 1860
        ysize 90

        background Solid("#101A26")
        padding (24, 16)

        hbox:

            spacing 20

            vbox:

                spacing 6

                text "CIV // TOPOLOGIA DA REDE":
                    style "phase03_title"

                text "FASE 03 — ANÁLISE DE GRAFOS":
                    style "phase03_subtitle"

            null width 100

            text "8 NÓS // 10 ARESTAS":
                style "phase03_label"


    # ========================================================
    # CORPO
    # ========================================================

    hbox:

        xpos 30
        ypos 135

        spacing 20


        # ----------------------------------------------------
        # MAPA
        # ----------------------------------------------------

        frame:

            background Solid("#101A26")
            padding (12, 12)

            vbox:

                spacing 10

                text "MAPA DA REDE":
                    style "phase03_label"

                if phase03_current_algorithm == "BFS":

                    text "SELECIONE O PRÓXIMO NÓ DA FILA":
                        style "phase03_small"

                else:

                    text "SELECIONE UM VIZINHO NÃO VISITADO":
                        style "phase03_small"

                use phase03_graph_map


        # ----------------------------------------------------
        # PAINEL LATERAL
        # ----------------------------------------------------

        vbox:

            spacing 14

            use phase03_algorithm_panel

            if phase03_current_algorithm == "BFS":

                use phase03_queue_panel

                use phase03_visited_panel

                use phase03_bfs_result_panel

            else:

                use phase03_stack_panel

                use phase03_visited_panel


    # ========================================================
    # FEEDBACK
    # ========================================================

    frame:

        xpos 30
        ypos 785

        xsize 1860
        ysize 65

        background Solid("#122333")
        padding (20, 10)

        text phase03_feedback:
            style "phase03_text"


    # ========================================================
    # CONSOLE
    # ========================================================

    frame:

        xpos 30
        ypos 865

        xsize 1860
        ysize 175

        background Solid("#0B1118")
        padding (20, 16)

        hbox:

            spacing 30

            use phase03_console


            # ------------------------------------------------
            # CONCLUSÃO
            # ------------------------------------------------

            if phase03_completed:

                vbox:

                    spacing 10

                    text "FASE CONCLUÍDA":
                        style "phase03_title"

                    text "BFS e DFS executadas com sucesso.":
                        style "phase03_text"

                    textbutton "CONCLUIR FASE":

                        action Return()

                        background Solid("#155C3D")
                        hover_background Solid("#238954")


    # ========================================================
    # ESC
    # ========================================================

    key "K_ESCAPE" action Function(
        phase03_ui_restart
    )