# ============================================================
# FASE 04 - O COFRE DOS ESTADOS
# Regras e fluxo do gameplay
# ============================================================

init python:

    def phase04_initialize():
        """Inicializa/reinicializa a árvore e prepara o primeiro estado."""
        store.phase04_tree = Phase04AVLTree()
        store.phase04_root = None
        store.phase04_progress = 0
        store.phase04_current_state = (
            store.phase04_states[0] if store.phase04_states else None
        )
        store.phase04_message = "O cofre está vazio. Insira o primeiro estado para iniciar."
        store.phase04_feedback = ""
        store.phase04_status = "EMPTY"
        store.phase04_search_value = ""
        store.phase04_search_result = None
        store.phase04_rotation_required = False
        store.phase04_rotation_direction = None
        store.phase04_rotation_target = None
        store.phase04_rotation_hint = ""

    def phase04_insert_current_state():
        """Insere o estado atual seguindo as regras de BST."""
        if store.phase04_current_state is None:
            store.phase04_message = "Não há estado pendente para inserção."
            store.phase04_feedback = ""
            renpy.restart_interaction()
            return

        if store.phase04_tree is None:
            phase04_initialize()

        key = store.phase04_current_state
        root, inserted = store.phase04_tree.insert_bst(key)
        store.phase04_root = store.phase04_tree.root

        if not inserted:
            store.phase04_message = "A chave {} já existe na árvore.".format(key)
            store.phase04_feedback = "INSERÇÃO NÃO REALIZADA"
            renpy.restart_interaction()
            return

        store.phase04_progress += 1
        store.phase04_current_state = (store.phase04_states[store.phase04_progress] if store.phase04_progress < store.phase04_total_states else None)
        store.phase04_status = "ACTIVE"
        store.phase04_feedback = "ESTADO {} INSERIDO".format(key)
        store.phase04_message = "Estado {} inserido seguindo a regra da árvore binária de busca.".format(key)

        if store.phase04_progress < store.phase04_total_states:
            store.phase04_current_state = store.phase04_states[store.phase04_progress]
        else:
            store.phase04_current_state = None
            store.phase04_status = "COMPLETE"
            store.phase04_message = "Todos os 7 estados foram inseridos."
            store.phase04_feedback = "CONSTRUÇÃO CONCLUÍDA"

        renpy.restart_interaction()

    def phase04_get_insertion_parent_and_side(key):
        """Returns (parent_key, side) for the pending BST insertion."""
        if store.phase04_tree is None or store.phase04_tree.root is None:
            return None, "ROOT"
        current = store.phase04_tree.root
        while True:
            if key < current.key:
                if current.left is None:
                    return current.key, "LEFT"
                current = current.left
            else:
                if current.right is None:
                    return current.key, "RIGHT"
                current = current.right

    def phase04_insert_choice(side):
        """Validate insertion side; pause progression when a simple rotation is needed."""
        total = len(store.phase04_states)
        progress = int(store.phase04_progress)

        if store.phase04_rotation_required:
            store.phase04_message = "Rebalanceie a árvore antes de inserir o próximo estado."
            store.phase04_feedback = "INSERÇÃO BLOQUEADA // ROTAÇÃO PENDENTE"
            renpy.restart_interaction()
            return

        if store.phase04_tree is None:
            store.phase04_tree = Phase04AVLTree()
            store.phase04_root = None

        if progress >= total:
            store.phase04_current_state = None
            store.phase04_status = "COMPLETE"
            store.phase04_message = "Todos os 7 estados já foram inseridos. A busca por 70 está disponível."
            store.phase04_feedback = "DESAFIO CONCLUÍDO"
            renpy.restart_interaction()
            return

        key = store.phase04_states[progress]
        store.phase04_current_state = key
        parent_key, correct_side = phase04_get_insertion_parent_and_side(key)

        if correct_side == "ROOT":
            if side != "ROOT":
                store.phase04_message = "A árvore está vazia. O primeiro estado deve ocupar a raiz."
                store.phase04_feedback = "ESCOLHA INCORRETA // DICA"
                renpy.restart_interaction()
                return
        elif side != correct_side:
            comparison = "menor" if correct_side == "LEFT" else "maior"
            destination = "esquerda" if correct_side == "LEFT" else "direita"
            store.phase04_message = "Dica: {} é {} que {}. Siga para a {}.".format(key, comparison, parent_key, destination)
            store.phase04_feedback = "ESCOLHA INCORRETA // TENTE NOVAMENTE"
            renpy.restart_interaction()
            return

        _, inserted = store.phase04_tree.insert_bst(key)
        store.phase04_root = store.phase04_tree.root
        if not inserted:
            store.phase04_message = "A chave {} já existe na árvore. A inserção foi cancelada.".format(key)
            store.phase04_feedback = "INSERÇÃO NÃO REALIZADA"
            renpy.restart_interaction()
            return

        store.phase04_progress = progress + 1
        store.phase04_search_result = None
        store.phase04_current_state = store.phase04_states[store.phase04_progress] if store.phase04_progress < total else None

        target, direction = store.phase04_tree.find_unbalanced_node()
        if target is not None:
            store.phase04_rotation_required = True
            store.phase04_rotation_target = target
            store.phase04_rotation_direction = direction
            store.phase04_status = "NEEDS_ROTATION"
            store.phase04_feedback = "DESEQUILÍBRIO DETECTADO // INSERÇÃO PAUSADA"
            if direction == "RIGHT":
                store.phase04_rotation_hint = "Caso LL: execute uma rotação simples à direita no nó {}.".format(target)
            else:
                store.phase04_rotation_hint = "Caso RR: execute uma rotação simples à esquerda no nó {}.".format(target)
            store.phase04_message = "O estado {} foi inserido, mas o próximo estado está bloqueado até o rebalanceamento.".format(key)
        elif store.phase04_progress >= total:
            store.phase04_status = "COMPLETE"
            store.phase04_feedback = "CONSTRUÇÃO CONCLUÍDA // BUSCA DISPONÍVEL"
            store.phase04_message = "Todos os 7 estados foram inseridos e a árvore está balanceada. Agora realize a busca pelo estado 70."
        else:
            store.phase04_status = "ACTIVE"
            store.phase04_feedback = "ESTADO {} INSERIDO CORRETAMENTE".format(key)
            store.phase04_message = "Estado {} inserido. A árvore permanece balanceada; próxima chave: {}.".format(key, store.phase04_current_state)

        renpy.restart_interaction()

    def phase04_execute_rotation(direction):
        """Executes the required LL/RR simple rotation, then unlocks next insertion."""
        if not store.phase04_rotation_required:
            store.phase04_message = "Nenhuma rotação é necessária neste momento."
            store.phase04_feedback = "ROTAÇÃO NÃO NECESSÁRIA"
            renpy.restart_interaction()
            return

        if direction != store.phase04_rotation_direction:
            store.phase04_message = "Rotação incorreta. Dica: {}".format(store.phase04_rotation_hint)
            store.phase04_feedback = "ROTAÇÃO INCORRETA // TENTE NOVAMENTE"
            renpy.restart_interaction()
            return

        target = store.phase04_rotation_target
        changed = store.phase04_tree.rotate_at_key(target, direction)
        store.phase04_root = store.phase04_tree.root
        if not changed:
            store.phase04_message = "Não foi possível aplicar a rotação no nó {}.".format(target)
            store.phase04_feedback = "ERRO NA ROTAÇÃO"
            renpy.restart_interaction()
            return

        store.phase04_rotation_required = False
        store.phase04_rotation_target = None
        store.phase04_rotation_direction = None
        store.phase04_rotation_hint = ""
        store.phase04_search_result = None

        if store.phase04_progress >= len(store.phase04_states):
            store.phase04_status = "COMPLETE"
            store.phase04_feedback = "ÁRVORE REBALANCEADA // BUSCA DISPONÍVEL"
            store.phase04_message = "Rotação aplicada. A árvore está balanceada e a busca pelo estado 70 está disponível."
        else:
            store.phase04_status = "ACTIVE"
            store.phase04_feedback = "ROTAÇÃO APLICADA // PRÓXIMA INSERÇÃO LIBERADA"
            store.phase04_message = "Rotação aplicada com sucesso. A árvore está balanceada; agora você pode inserir o próximo estado {}.".format(store.phase04_current_state)

        renpy.restart_interaction()

    def phase04_search_state(key):
        """Busca uma chave na árvore e armazena resultado e caminho."""
        if store.phase04_tree is None or store.phase04_tree.root is None:
            store.phase04_search_result = {
                "found": False,
                "path": [],
                "message": "A árvore está vazia.",
            }
        else:
            node, path = store.phase04_tree.search(key)
            store.phase04_search_result = {
                "found": node is not None,
                "path": path,
                "message": (
                    "Estado {} encontrado.".format(key)
                    if node is not None
                    else "Estado {} não encontrado.".format(key)
                ),
            }

        store.phase04_message = store.phase04_search_result["message"]
        store.phase04_feedback = "BUSCA CONCLUÍDA"
        renpy.restart_interaction()


    def phase04_search_input(value):
        """Valida a entrada da busca e evita erro com campo vazio/inválido."""
        try:
            key = int(value)
        except (TypeError, ValueError):
            store.phase04_message = "Informe uma chave numérica para realizar a busca."
            store.phase04_feedback = "BUSCA NÃO EXECUTADA"
            renpy.restart_interaction()
            return
        phase04_search_state(key)


    def phase04_resolver():
        """Resolve automaticamente a inserção AVL e a busca final usando as funções de gameplay."""
        phase04_initialize()

        # Executa todas as inserções seguindo o lado calculado pela lógica original.
        while store.phase04_progress < len(store.phase04_states):
            key = store.phase04_states[store.phase04_progress]
            _, side = phase04_get_insertion_parent_and_side(key)
            phase04_insert_choice(side)

            # Se a inserção exigir rotação, aplica a direção determinada pelo jogo.
            if store.phase04_rotation_required:
                direction = store.phase04_rotation_direction
                phase04_execute_rotation(direction)

        # Busca o estado-alvo usando a rotina de busca normal.
        phase04_search_state(70)

        if store.phase04_search_result and store.phase04_search_result.get("found", False):
            store.phase04_seal_recovered = True
            store.phase04_feedback = "RESOLVEDOR // DESAFIO CONCLUÍDO"
            store.phase04_message = "Árvore AVL construída, rebalanceada e estado 70 localizado. Selo 04 recuperado."
        else:
            store.phase04_seal_recovered = False
            store.phase04_feedback = "RESOLVEDOR // FALHA"
            store.phase04_message = "O resolvedor não conseguiu localizar o estado 70."

        renpy.restart_interaction()

    def phase04_reset_challenge():
        phase04_initialize()
        renpy.restart_interaction()

    def phase04_get_tree_height():
        if store.phase04_tree is None:
            return 0
        return store.phase04_tree.height(store.phase04_tree.root)

    def phase04_get_node_count():
        if store.phase04_tree is None:
            return 0
        return store.phase04_tree.count()

    def phase04_get_root_balance():
        if store.phase04_tree is None or store.phase04_tree.root is None:
            return 0
        return store.phase04_tree.balance_factor(store.phase04_tree.root)

    def phase04_is_balanced():
        """Verifica se todos os nós possuem FB entre -1 e +1."""
        if store.phase04_tree is None:
            return True

        def check(node):
            if node is None:
                return True
            bf = store.phase04_tree.balance_factor(node)
            if bf < -1 or bf > 1:
                return False
            return check(node.left) and check(node.right)

        return check(store.phase04_tree.root)
