# ============================================================
# FASE 04 - O COFRE DOS ESTADOS
# Estruturas de dados (BST/AVL)
# ============================================================

init python:

    class Phase04AVLNode:
        def __init__(self, key):
            self.key = key
            self.left = None
            self.right = None
            self.height = 1


    class Phase04AVLTree:
        def __init__(self):
            self.root = None

        def height(self, node):
            if node is None:
                return 0
            return node.height

        def balance_factor(self, node):
            if node is None:
                return 0
            return self.height(node.left) - self.height(node.right)

        def update_height(self, node):
            if node is not None:
                node.height = max(self.height(node.left), self.height(node.right)) + 1

        def insert_bst(self, key):
            """Inserção BST, sem rebalanceamento automático nesta etapa."""
            if self.root is None:
                self.root = Phase04AVLNode(key)
                return self.root, True

            inserted = [False]

            def insert_rec(node, value):
                if node is None:
                    inserted[0] = True
                    return Phase04AVLNode(value)

                if value < node.key:
                    node.left = insert_rec(node.left, value)
                elif value > node.key:
                    node.right = insert_rec(node.right, value)
                # Chaves iguais não são inseridas.

                self.update_height(node)
                return node

            self.root = insert_rec(self.root, key)
            return self.root, inserted[0]

        def search(self, key):
            current = self.root
            path = []
            while current is not None:
                path.append(current.key)
                if key == current.key:
                    return current, path
                current = current.left if key < current.key else current.right
            return None, path

        def rotate_right(self, y):
            if y is None or y.left is None:
                return y
            x = y.left
            t2 = x.right
            x.right = y
            y.left = t2
            self.update_height(y)
            self.update_height(x)
            return x

        def rotate_left(self, x):
            if x is None or x.right is None:
                return x
            y = x.right
            t2 = y.left
            y.left = x
            x.right = t2
            self.update_height(x)
            self.update_height(y)
            return y

        def count(self, node=None):
            if node is None:
                node = self.root
                if node is None:
                    return 0

            def count_rec(current):
                if current is None:
                    return 0
                return 1 + count_rec(current.left) + count_rec(current.right)

            return count_rec(node)

        def inorder(self):
            result = []
            def visit(node):
                if node is None:
                    return
                visit(node.left)
                result.append(node.key)
                visit(node.right)
            visit(self.root)
            return result

        def visual_nodes(self):
            """Retorna nós com posição normalizada (0..1) para a screen."""
            result = []
            if self.root is None:
                return result

            def visit(node, depth, x_min, x_max, parent_key=None, side=None):
                if node is None:
                    return
                x = (x_min + x_max) / 2.0
                result.append({
                    "key": node.key,
                    "depth": depth,
                    "x": x,
                    "parent": parent_key,
                    "side": side,
                    "balance": self.balance_factor(node),
                    "height": node.height,
                })
                visit(node.left, depth + 1, x_min, x, node.key, "LEFT")
                visit(node.right, depth + 1, x, x_max, node.key, "RIGHT")

            visit(self.root, 0, 0.0, 1.0)
            return result


        def find_unbalanced_node(self):
            """Returns (node_key, rotation) for the deepest unbalanced LL/RR node."""
            candidates = []

            def visit(node, depth):
                if node is None:
                    return
                visit(node.left, depth + 1)
                visit(node.right, depth + 1)
                bf = self.balance_factor(node)
                if bf > 1 and node.left is not None and self.balance_factor(node.left) >= 0:
                    candidates.append((depth, node.key, "RIGHT"))
                elif bf < -1 and node.right is not None and self.balance_factor(node.right) <= 0:
                    candidates.append((depth, node.key, "LEFT"))

            visit(self.root, 0)
            if not candidates:
                return None, None
            candidates.sort(key=lambda item: item[0], reverse=True)
            _, key, direction = candidates[0]
            return key, direction

        def rotate_at_key(self, key, direction):
            """Applies a simple rotation at the selected node and reconnects its parent."""
            def rotate_rec(node):
                if node is None:
                    return node, False
                if node.key == key:
                    if direction == "RIGHT":
                        return self.rotate_right(node), True
                    if direction == "LEFT":
                        return self.rotate_left(node), True
                    return node, False
                node.left, changed = rotate_rec(node.left)
                if changed:
                    self.update_height(node)
                    return node, True
                node.right, changed = rotate_rec(node.right)
                if changed:
                    self.update_height(node)
                    return node, True
                return node, False

            self.root, changed = rotate_rec(self.root)
            self.refresh_heights()
            return changed

        def refresh_heights(self):
            def refresh(node):
                if node is None:
                    return 0
                left = refresh(node.left)
                right = refresh(node.right)
                node.height = max(left, right) + 1
                return node.height
            return refresh(self.root)
