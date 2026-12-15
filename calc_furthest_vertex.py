from calculate_dp_table import calculate_dp_table
import networkx as nx
import matplotlib.pyplot as plt
import random






def calc_furthest_vertex(G, dp_table, root):

    root_neighbors = list(G.neighbors(root))

    # find largest root neighbor
    largest_root_neighbor = None
    largest_value = -1
    
    for neighbor in root_neighbors:

        if dp_table[neighbor]["height"] > largest_value:
            largest_value = dp_table[neighbor]["height"]
            largest_root_neighbor = neighbor

    furthest_vertex = dp_table[largest_root_neighbor]["node"]

    return furthest_vertex 


