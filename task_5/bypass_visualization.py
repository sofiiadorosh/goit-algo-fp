import uuid
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title=""):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors, font_color="white")
    plt.show()


def generate_blue_shades(n):
    colors = []
    for i in range(n):
        factor = 0.1 + (0.8 * i / max(1, n - 1))
        color = mcolors.to_hex((0.1 * factor, 0.3 * factor, 0.4 + (0.6 * factor)))
        colors.append(color)
    return colors


def reset_colors(node):
    if node:
        node.color = "skyblue"
        reset_colors(node.left)
        reset_colors(node.right)


def visualize_dfs(root):
    if not root:
        return
    reset_colors(root)
    stack = [root]
    visited_order = []
    while stack:
        node = stack.pop()
        visited_order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    colors = generate_blue_shades(len(visited_order))
    for i, node in enumerate(visited_order):
        node.color = colors[i]
    draw_tree(root, title="DFS Traversal (Dark to Light Blue)")


def visualize_bfs(root):
    if not root:
        return
    reset_colors(root)
    queue = [root]
    visited_order = []
    while queue:
        node = queue.pop(0)
        visited_order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    colors = generate_blue_shades(len(visited_order))
    for i, node in enumerate(visited_order):
        node.color = colors[i]
    draw_tree(root, title="BFS Traversal (Dark to Light Blue)")


root = Node(0)
root.left = Node(4)
root.left.left = Node(5)
root.left.right = Node(10)
root.right = Node(1)
root.right.left = Node(3)
root.right.right = Node(7)

visualize_dfs(root)
visualize_bfs(root)