from graphviz import Digraph
from pathlib import Path

def add_node_and_edges(dot, node):
    if node is None:
        return    
    node_id = str(id(node))
    node_label = f"{node.score}\n(h={node.height})"
    dot.node(node_id, node_label, 
            shape='box',
            style='filled',
            fillcolor='lightblue',
            fontname='Arial')
    if node.left:
        dot.edge(node_id, str(id(node.left)))
        add_node_and_edges(dot, node.left)
        
    if node.right:
        dot.edge(node_id, str(id(node.right)))
        add_node_and_edges(dot, node.right)

def print_tree_structure(root):
    dot = Digraph(comment='AVL Tree')
    dot.attr(rankdir='TB')
    add_node_and_edges(dot, root)
    output_path = Path(__file__).parent.parent / 'avl_tree'
    dot.render(str(output_path), view=False, format='png')
    print(f"Графическое представление дерева сохранено в файл: {output_path}.png")