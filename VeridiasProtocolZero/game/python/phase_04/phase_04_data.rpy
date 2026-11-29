# ============================================================
# FASE 04 - O COFRE DOS ESTADOS
# Dados e estado do gameplay
# ============================================================

# A árvore começa vazia. A sequência é provisória e será validada
# quando definirmos o roteiro definitivo dos 7 estados.
default phase04_root = None
default phase04_tree = None

default phase04_states = [30, 20, 10, 40, 50, 60, 70]
default phase04_progress = 0
default phase04_total_states = 7
default phase04_current_state = None

default phase04_message = "O cofre está vazio. Insira o primeiro estado para iniciar."
default phase04_feedback = ""
default phase04_status = "EMPTY"

default phase04_search_value = ""
default phase04_search_result = None

default phase04_rotation_required = False
default phase04_rotation_direction = None

default phase04_seal_recovered = False
