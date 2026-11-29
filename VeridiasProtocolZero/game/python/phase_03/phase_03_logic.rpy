# ============================================================
# FASE 03 - LÓGICA
# O MAPA DAS SEÇÕES
# BFS / DFS
# Ren'Py 8.6.1
# ============================================================


init python:

    # ========================================================
    # INICIALIZAÇÃO DA FASE
    # ========================================================

    def phase03_initialize():

        global phase03_current_algorithm

        global phase03_bfs_queue
        global phase03_bfs_discovered
        global phase03_bfs_visited
        global phase03_bfs_parent
        global phase03_bfs_current
        global phase03_bfs_path
        global phase03_bfs_completed

        global phase03_dfs_stack
        global phase03_dfs_visited
        global phase03_dfs_current
        global phase03_dfs_completed
        global phase03_dfs_started

        global phase03_node_states
        global phase03_edge_states

        global phase03_feedback
        global phase03_hint_index
        global phase03_completed
        global phase03_initialized


        # ----------------------------------------------------
        # BFS
        # ----------------------------------------------------

        phase03_current_algorithm = "BFS"

        phase03_bfs_queue = Phase03Queue()

        phase03_bfs_discovered = []
        phase03_bfs_visited = []
        phase03_bfs_parent = {}

        phase03_bfs_current = None
        phase03_bfs_path = []

        phase03_bfs_completed = False


        # ----------------------------------------------------
        # DFS
        # ----------------------------------------------------

        phase03_dfs_stack = Phase03Stack()

        phase03_dfs_visited = []

        phase03_dfs_current = None

        phase03_dfs_completed = False
        phase03_dfs_started = False


        # ----------------------------------------------------
        # ESTADOS VISUAIS DOS NÓS
        # ----------------------------------------------------

        phase03_node_states = {}

        for node in PHASE03_NODES:

            phase03_node_states[node] = "normal"


        # ----------------------------------------------------
        # ESTADOS VISUAIS DAS ARESTAS
        # ----------------------------------------------------

        phase03_edge_states = {}

        for edge in PHASE03_EDGES:

            a = edge[0]
            b = edge[1]

            phase03_edge_states[(a, b)] = "normal"
            phase03_edge_states[(b, a)] = "normal"


        # ----------------------------------------------------
        # FEEDBACK / DICAS
        # ----------------------------------------------------

        phase03_feedback = (
            "BFS: selecione o primeiro nó da fila para iniciar."
        )

        phase03_hint_index = 0

        phase03_completed = False

        phase03_initialized = True


        # ----------------------------------------------------
        # INÍCIO DA BFS
        # ----------------------------------------------------

        phase03_bfs_queue.enqueue("A")

        phase03_bfs_discovered.append("A")

        phase03_node_states["A"] = "queued"


        phase03_feedback = (
            "A fila foi inicializada com o nó A. "
            "Clique em A para iniciar o processamento."
        )


    # ========================================================
    # ESTADO DAS ARESTAS
    # ========================================================

    def phase03_get_edge_state(a, b):

        return phase03_edge_states.get(
            (a, b),
            "normal"
        )


    def phase03_set_edge_state(a, b, state):

        phase03_edge_states[(a, b)] = state
        phase03_edge_states[(b, a)] = state


    # ========================================================
    # VIZINHOS EM ORDEM ALFABÉTICA
    # ========================================================

    def phase03_get_sorted_neighbors(node):

        neighbors = PHASE03_ADJACENCY.get(
            node,
            []
        )

        return sorted(neighbors)


    # ========================================================
    # BFS - PRÓXIMO NÓ ESPERADO
    # ========================================================

    def phase03_bfs_expected_next():

        if phase03_bfs_completed:
            return None

        if phase03_bfs_queue.is_empty():
            return None

        return phase03_bfs_queue.peek()


    # ========================================================
    # BFS - RECONSTRUÇÃO DO CAMINHO
    # ========================================================

    def phase03_bfs_reconstruct_path(target):

        path = []

        current = target

        while current is not None:

            path.append(current)

            current = phase03_bfs_parent.get(
                current,
                None
            )

        path.reverse()

        return path


    # ========================================================
    # BFS - PROCESSAMENTO DO NÓ
    # ========================================================

    def phase03_bfs_process_selected_node(node):

        global phase03_bfs_current
        global phase03_bfs_visited
        global phase03_bfs_discovered
        global phase03_bfs_parent
        global phase03_bfs_completed
        global phase03_bfs_path
        global phase03_feedback


        # ----------------------------------------------------
        # VALIDAR CONCLUSÃO
        # ----------------------------------------------------

        if phase03_bfs_completed:

            phase03_feedback = (
                "A BFS já foi concluída."
            )

            return False


        expected_node = phase03_bfs_expected_next()


        # ----------------------------------------------------
        # VALIDAR FILA
        # ----------------------------------------------------

        if expected_node is None:

            phase03_feedback = (
                "Não há mais nós aguardando processamento."
            )

            return False


        # ----------------------------------------------------
        # VALIDAR ESCOLHA
        # ----------------------------------------------------

        if node != expected_node:

            phase03_feedback = (
                "ERRO: nó incorreto! "
                "A BFS utiliza uma fila FIFO. "
                "Escolha o primeiro nó da fila."
            )

            return False


        # ----------------------------------------------------
        # PROCESSAR NÓ CORRETO
        # ----------------------------------------------------

        phase03_bfs_current = node

        phase03_bfs_queue.dequeue()


        if node not in phase03_bfs_visited:

            phase03_bfs_visited.append(node)


        phase03_node_states[node] = "visited"


        # ----------------------------------------------------
        # DESCOBRIR VIZINHOS
        # ----------------------------------------------------

        neighbors = phase03_get_sorted_neighbors(node)

        discovered_now = []


        for neighbor in neighbors:

            # ------------------------------------------------
            # DESCOBRIR NOVO NÓ
            # ------------------------------------------------

            if neighbor not in phase03_bfs_discovered:

                phase03_bfs_discovered.append(neighbor)

                phase03_bfs_parent[neighbor] = node

                phase03_bfs_queue.enqueue(neighbor)

                phase03_node_states[neighbor] = "queued"

                phase03_set_edge_state(
                    node,
                    neighbor,
                    "explored"
                )

                discovered_now.append(neighbor)


            # ------------------------------------------------
            # ARESTA JÁ CONHECIDA
            # ------------------------------------------------

            else:

                phase03_set_edge_state(
                    node,
                    neighbor,
                    "explored"
                )


        # ----------------------------------------------------
        # FEEDBACK
        # ----------------------------------------------------

        if discovered_now:

            phase03_feedback = (
                "CORRETO! Nó %s processado. "
                "Novos nós descobertos: %s."
                % (
                    node,
                    ", ".join(discovered_now)
                )
            )

        else:

            phase03_feedback = (
                "CORRETO! Nó %s processado. "
                "Nenhum novo vizinho foi descoberto."
                % node
            )


        # ----------------------------------------------------
        # CONCLUSÃO DA BFS
        # ----------------------------------------------------

        if phase03_bfs_queue.is_empty():

            phase03_bfs_completed = True


            # ------------------------------------------------
            # RECONSTRUIR CAMINHO PARA F
            # ------------------------------------------------

            phase03_bfs_path = (
                phase03_bfs_reconstruct_path("F")
            )


            # ------------------------------------------------
            # DESTACAR NÓS DO CAMINHO
            # ------------------------------------------------

            for path_node in phase03_bfs_path:

                phase03_node_states[path_node] = "path"


            # ------------------------------------------------
            # DESTACAR ARESTAS DO CAMINHO
            # ------------------------------------------------

            for i in range(
                len(phase03_bfs_path) - 1
            ):

                a = phase03_bfs_path[i]
                b = phase03_bfs_path[i + 1]

                phase03_set_edge_state(
                    a,
                    b,
                    "path"
                )


            phase03_feedback = (
                "BFS CONCLUÍDA! "
                "Todos os nós foram visitados. "
                "Caminho encontrado: %s. "
                "Agora você pode iniciar a DFS."
                % " → ".join(phase03_bfs_path)
            )


        return True


    # ========================================================
    # BFS - ESCOLHA PELO JOGADOR
    # ========================================================

    def phase03_ui_choose_bfs_node(node):

        global phase03_feedback


        # ----------------------------------------------------
        # VALIDAR CONCLUSÃO
        # ----------------------------------------------------

        if phase03_bfs_completed:

            phase03_feedback = (
                "A BFS já foi concluída. "
                "Inicie a DFS para continuar."
            )

            return


        expected_node = phase03_bfs_expected_next()


        # ----------------------------------------------------
        # VALIDAR PRÓXIMO NÓ
        # ----------------------------------------------------

        if expected_node is None:

            phase03_feedback = (
                "Não há nó aguardando processamento."
            )

            return


        # ----------------------------------------------------
        # ESCOLHA INCORRETA
        # ----------------------------------------------------

        if node != expected_node:

            phase03_feedback = (
                "ERRO: nó incorreto! "
                "A BFS utiliza FIFO "
                "(First In, First Out). "
                "Selecione o primeiro nó da fila."
            )

            return


        # ----------------------------------------------------
        # ESCOLHA CORRETA
        # ----------------------------------------------------

        phase03_bfs_process_selected_node(node)


    # ========================================================
    # DFS - INICIALIZAÇÃO
    # ========================================================

    def phase03_initialize_dfs():

        global phase03_current_algorithm

        global phase03_dfs_stack
        global phase03_dfs_visited
        global phase03_dfs_current
        global phase03_dfs_completed
        global phase03_dfs_started

        global phase03_node_states
        global phase03_edge_states

        global phase03_bfs_path

        global phase03_feedback


        # ----------------------------------------------------
        # BFS PRECISA ESTAR CONCLUÍDA
        # ----------------------------------------------------

        if not phase03_bfs_completed:

            phase03_feedback = (
                "Conclua a BFS antes de iniciar a DFS."
            )

            return False


        # ----------------------------------------------------
        # ALTERAR ALGORITMO
        # ----------------------------------------------------

        phase03_current_algorithm = "DFS"


        # ----------------------------------------------------
        # REINICIALIZAR PILHA
        # ----------------------------------------------------

        phase03_dfs_stack = Phase03Stack()

        phase03_dfs_visited = []

        phase03_dfs_current = "A"

        phase03_dfs_completed = False

        phase03_dfs_started = True


        # ----------------------------------------------------
        # RESET VISUAL DOS NÓS
        # ----------------------------------------------------

        for node in PHASE03_NODES:

            phase03_node_states[node] = "normal"


        # ----------------------------------------------------
        # RESET VISUAL DAS ARESTAS
        # ----------------------------------------------------
        #
        # IMPORTANTE:
        # Remove o estado "explored" e "path" da BFS.
        # Assim, as arestas voltam à cor padrão.
        #
        # ----------------------------------------------------

        for edge in PHASE03_EDGES:

            a = edge[0]
            b = edge[1]

            phase03_set_edge_state(
                a,
                b,
                "normal"
            )


        # ----------------------------------------------------
        # LIMPAR CAMINHO VISUAL DA BFS
        # ----------------------------------------------------

        phase03_bfs_path = []


        # ----------------------------------------------------
        # INÍCIO DA DFS
        # ----------------------------------------------------

        phase03_dfs_stack.push("A")

        phase03_dfs_visited.append("A")

        phase03_node_states["A"] = "current"


        phase03_feedback = (
            "DFS iniciada em A. "
            "Escolha um vizinho não visitado do nó atual."
        )


        return True


    # ========================================================
    # DFS - VIZINHOS DISPONÍVEIS
    # ========================================================

    def phase03_dfs_available_neighbors():

        if phase03_dfs_stack.is_empty():

            return []


        current = phase03_dfs_stack.peek()

        neighbors = phase03_get_sorted_neighbors(
            current
        )

        available = []


        for neighbor in neighbors:

            if neighbor not in phase03_dfs_visited:

                available.append(neighbor)


        return available


    # ========================================================
    # DFS - ESCOLHER VIZINHO
    # ========================================================

    def phase03_dfs_choose_neighbor(node):

        global phase03_dfs_current
        global phase03_dfs_visited
        global phase03_dfs_completed

        global phase03_completed
        global phase03_node_states
        global phase03_feedback


        # ----------------------------------------------------
        # VALIDAR INÍCIO
        # ----------------------------------------------------

        if not phase03_dfs_started:

            phase03_feedback = (
                "A DFS ainda não foi iniciada."
            )

            return False


        # ----------------------------------------------------
        # VALIDAR CONCLUSÃO
        # ----------------------------------------------------

        if phase03_dfs_completed:

            phase03_feedback = (
                "A DFS já foi concluída."
            )

            return False


        # ----------------------------------------------------
        # VALIDAR PILHA
        # ----------------------------------------------------

        if phase03_dfs_stack.is_empty():

            phase03_feedback = (
                "A pilha está vazia."
            )

            return False


        current = phase03_dfs_stack.peek()

        available = phase03_dfs_available_neighbors()


        # ----------------------------------------------------
        # VALIDAR ESCOLHA
        # ----------------------------------------------------

        if node not in available:


            if node in phase03_dfs_visited:

                phase03_feedback = (
                    "ERRO: esse nó já foi visitado. "
                    "Escolha um vizinho ainda não visitado."
                )


            else:

                phase03_feedback = (
                    "ERRO: escolha um vizinho conectado "
                    "ao nó atual %s."
                    % current
                )


            return False


        # ----------------------------------------------------
        # MOVIMENTO CORRETO
        # ----------------------------------------------------

        phase03_node_states[current] = "visited"


        phase03_set_edge_state(
            current,
            node,
            "explored"
        )


        # ----------------------------------------------------
        # PUSH NA PILHA
        # ----------------------------------------------------

        phase03_dfs_stack.push(node)

        phase03_dfs_visited.append(node)

        phase03_dfs_current = node

        phase03_node_states[node] = "current"


        phase03_feedback = (
            "CORRETO! DFS avançou de %s para %s."
            % (
                current,
                node
            )
        )


        # ----------------------------------------------------
        # RETROCESSO AUTOMÁTICO
        # ----------------------------------------------------

        phase03_dfs_auto_backtrack()


        # ----------------------------------------------------
        # CONCLUSÃO
        # ----------------------------------------------------

        if len(phase03_dfs_visited) == len(
            PHASE03_NODES
        ):

            phase03_dfs_completed = True

            phase03_completed = True

            phase03_current_algorithm = "DFS"


            phase03_feedback = (
                "DFS CONCLUÍDA! "
                "Todos os nós foram visitados. "
                "A fase foi concluída com sucesso."
            )


            return True


        return True


    # ========================================================
    # DFS - RETROCESSO AUTOMÁTICO
    # ========================================================

    def phase03_dfs_auto_backtrack():

        global phase03_dfs_current
        global phase03_node_states
        global phase03_feedback


        if phase03_dfs_stack.is_empty():

            return


        # ----------------------------------------------------
        # CONTINUAR RETROCEDENDO ENQUANTO NÃO HOUVER
        # VIZINHOS NÃO VISITADOS
        # ----------------------------------------------------

        while not phase03_dfs_stack.is_empty():

            current = phase03_dfs_stack.peek()

            available = (
                phase03_dfs_available_neighbors()
            )


            # ------------------------------------------------
            # EXISTE VIZINHO DISPONÍVEL
            # ------------------------------------------------

            if available:

                phase03_dfs_current = current

                phase03_node_states[current] = "current"

                return


            # ------------------------------------------------
            # SEM VIZINHOS: POP
            # ------------------------------------------------

            popped = phase03_dfs_stack.pop()

            phase03_node_states[popped] = "visited"


            # ------------------------------------------------
            # PILHA VAZIA
            # ------------------------------------------------

            if phase03_dfs_stack.is_empty():

                phase03_dfs_current = None

                return


            # ------------------------------------------------
            # RETORNAR PARA O NÓ ANTERIOR
            # ------------------------------------------------

            parent = phase03_dfs_stack.peek()

            phase03_dfs_current = parent

            phase03_node_states[parent] = "current"


            phase03_feedback = (
                "RETROCESSO AUTOMÁTICO: "
                "o nó %s não possui vizinhos não visitados. "
                "Retornando para %s."
                % (
                    popped,
                    parent
                )
            )


    # ========================================================
    # DFS - INICIAR PELA INTERFACE
    # ========================================================

    def phase03_ui_start_dfs():

        phase03_initialize_dfs()


    # ========================================================
    # DICAS - AÇÃO SEGURA PARA A INTERFACE
    # ========================================================

    def phase03_ui_show_hint():

        phase03_get_hint()

        # Não retornar o texto da dica à ação da tela.
        return None


    # ========================================================
    # DICAS
    # ========================================================

    def phase03_get_hint():

        global phase03_hint_index
        global phase03_feedback


        # ----------------------------------------------------
        # DICAS BFS
        # ----------------------------------------------------

        if phase03_current_algorithm == "BFS":

            hints = [

                "A BFS utiliza uma fila. "
                "O primeiro elemento inserido é o primeiro a sair.",

                "Observe o início da fila. "
                "Você deve processar o nó que está nessa posição.",

                "FIFO significa First In, First Out. "
                "Não pule os nós que estão antes na fila."

            ]


            hint = hints[
                phase03_hint_index % len(hints)
            ]

            phase03_hint_index += 1


            phase03_feedback = (
                "DICA: %s"
                % hint
            )


            return hint


        # ----------------------------------------------------
        # DICAS DFS
        # ----------------------------------------------------

        if phase03_current_algorithm == "DFS":

            hints = [

                "DFS utiliza uma pilha. "
                "Continue explorando o caminho atual.",

                "Escolha um vizinho conectado ao nó do topo "
                "da pilha e que ainda não foi visitado.",

                "Quando não houver vizinhos não visitados, "
                "o algoritmo retrocede para um nó anterior."

            ]


            hint = hints[
                phase03_hint_index % len(hints)
            ]

            phase03_hint_index += 1


            phase03_feedback = (
                "DICA: %s"
                % hint
            )


            return hint


        return None


    # ========================================================
    # RESOLVEDOR AUTOMÁTICO
    # ========================================================

    def phase03_resolver():

        global phase03_feedback
        global phase03_completed
        global phase03_seal_recovered

        # Resolver a BFS usando a mesma função de processamento.
        bfs_guard = 0
        while not phase03_bfs_completed and bfs_guard < len(PHASE03_NODES) + 2:
            expected = phase03_bfs_expected_next()
            if expected is None:
                break
            phase03_bfs_process_selected_node(expected)
            bfs_guard += 1

        if not phase03_bfs_completed:
            phase03_feedback = "RESOLVEDOR: não foi possível concluir a BFS."
            return False

        # Iniciar DFS pela rotina original.
        if not phase03_dfs_started:
            if not phase03_initialize_dfs():
                phase03_feedback = "RESOLVEDOR: não foi possível iniciar a DFS."
                return False

        # Executar DFS usando escolhas válidas e a lógica de backtracking existente.
        dfs_guard = 0
        max_steps = len(PHASE03_NODES) * len(PHASE03_NODES)

        while not phase03_dfs_completed and dfs_guard < max_steps:
            available = phase03_dfs_available_neighbors()

            if not available:
                phase03_dfs_auto_backtrack()
                # Caso o retrocesso deixe a pilha vazia antes de completar,
                # interrompe para não entrar em loop.
                if phase03_dfs_stack.is_empty():
                    break
                continue

            # A regra existente escolhe vizinhos em ordem alfabética.
            chosen = available[0]
            if not phase03_dfs_choose_neighbor(chosen):
                phase03_feedback = "RESOLVEDOR: erro ao executar a DFS."
                return False

            dfs_guard += 1

        if not phase03_completed:
            phase03_feedback = "RESOLVEDOR: a DFS não foi concluída."
            return False

        phase03_seal_recovered = True
        phase03_feedback = (
            "RESOLVEDOR CONCLUÍDO! BFS e DFS executadas com sucesso. "
            "SELO 03 RECUPERADO."
        )
        return True


    # ========================================================
    # REINICIAR FASE
    # ========================================================

    def phase03_restart():

        phase03_initialize()


    def phase03_ui_restart():

        phase03_restart()


    # ========================================================
    # WRAPPERS DA INTERFACE
    # ========================================================

    def phase03_ui_process_bfs():

        global phase03_feedback

        phase03_feedback = (
            "Selecione diretamente o próximo nó no mapa."
        )


    def phase03_ui_choose_node(node):

        if phase03_current_algorithm == "BFS":

            phase03_ui_choose_bfs_node(node)


        elif phase03_current_algorithm == "DFS":

            phase03_dfs_choose_neighbor(node)


    # ========================================================
    # VERIFICAR CONCLUSÃO
    # ========================================================

    def phase03_is_completed():

        return phase03_completed