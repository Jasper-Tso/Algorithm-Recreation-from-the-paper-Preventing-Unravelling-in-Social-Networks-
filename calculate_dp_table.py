import networkx as nx
import matplotlib.pyplot as plt


table = {}
visitted_vertices = []

def explore(vertex, root, G):

    if vertex == root:
        return

    neighbors = list(G.neighbors(vertex))
    unprocessed = [n for n in neighbors if n not in table]
    
    if len(unprocessed) == 1:
    
        visitted_vertices.append(vertex)

        parent = unprocessed[0] # parent is defined as neihgbor which is not in hte table
        children = [v for v in neighbors if v in table] # children are any neighbors v in the table

        # find largest height amongst all children
        largest_height = -1
        largest_vertex = None 
        
        for child in children:

            if table[child]["height"] > largest_height:
                largest_height = table[child]["height"]
                largest_vertex = table[child]["node"]

        table[vertex] = {"node": largest_vertex, "height": largest_height + 1}
        explore(vertex=parent, root=root, G=G)






def calculate_dp_table(G, root):

    global table, visitted_vertices
    
    # find all leaves (degree 1), making sure to exclude the root
    leaves = [node for node, degree in G.degree() if degree == 1 and node != root]

    # populate the table with the leaves
    for node in leaves:
        table[node] = {"node": node, "height": 0}

    visitted_vertices.clear()
    visitted_vertices.extend(leaves) 

    # explore upward from every leaf's parent
    for leaf in leaves:
        neighbors = list(G.neighbors(leaf))
        if neighbors:
            parent = neighbors[0]
            explore(vertex=parent, root=root, G=G)

    # Explicitly evaluate the root node if it has children in the table
    root_children = [n for n in G.neighbors(root) if n in table]
    if root_children:
        best_child = max(root_children, key=lambda c: table[c]["height"])
        table[root] = {
            "node": table[best_child]["node"], 
            "height": table[best_child]["height"] + 1
        }
    else:
        table[root] = {"node": root, "height": 0}

    temp_table = table.copy()

    # Clear global variables
    table.clear()
    visitted_vertices.clear()

    return temp_table



# Create a sample tree structure
# G = nx.Graph()
# edges = [
# ("root", "A1"), 
#     ("root", "B1"), 
#     ("root", "C1"),
    
#     # Path A: Forks heavily at A1
#     ("A1", "A2"), 
#     ("A1", "A3"),
#     ("A2", "A4"), 
#     ("A2", "A5"),
    
#     # Path B: A longer, narrower single chain
#     ("B1", "B2"), 
#     ("B2", "B3"), 
#     ("B3", "B4"),
    
#     # Path C: Wide fan-out structure
#     ("C1", "C2"), 
#     ("C1", "C3"), 
#     ("C1", "C4"),
#     ("C2", "C5"),
#     ("C4", "C6")
# ]

# G.add_edges_from(edges)

# dp_table = calculate_dp_table(G=G)

# print(dp_table, table, visitted_vertices)

# nx.draw(
#     G,
#     with_labels=True,
#     node_color="lightblue",
#     node_size=75,
#     font_weight="bold",
# )

# # 3. Display (or save) the plot
# plt.show()
