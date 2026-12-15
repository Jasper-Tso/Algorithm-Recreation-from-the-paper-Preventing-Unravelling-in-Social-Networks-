from calculate_dp_table import calculate_dp_table
import networkx as nx
import matplotlib.pyplot as plt
from find_v1 import find_v1
from get_dfs_path import get_dfs_path
from calc_furthest_vertex import calc_furthest_vertex
from create_sample_network import create_sample_network
from remove_core import remove_core
import pandas as pd




def find_v2(G, v1):

    H = G.copy()

    path = get_dfs_path(G=G, start=v1, goal="root")

    # find all instances of forks in our graph where the forks will be cut off
    forks = []

    for node in path:
        for neighbor in H.neighbors(node):
            if neighbor not in path and neighbor != "root":
                forks.append(neighbor)

    # remove the edges / vertices of path 
    for node in path:
        if node != "root":
            H.remove_node(node)

    # cretae adjacencies between fork root and 
    for fork in forks:
        H.add_edge("root", fork)

    # find v2 by calculating the dp table for the new graph and then finding the vertex with
    # the highest height value to then find the path leading to v2
    new_dp_table = calculate_dp_table(root="root", G=H)

    v2 = calc_furthest_vertex(G=H, dp_table=new_dp_table, root="root")

    return v2, new_dp_table









# G = create_sample_network()
# R, S = remove_core(G=G, k=2)

# v1, _ = find_v1(G=R)
# v2, dp_table = find_v2(G=R, v1=v1)

# print(v1, v2)

# df = pd.DataFrame(dp_table)
# print(df)


# nx.draw(
#     G=R,
#     with_labels=True,
#     node_color="lightblue",
#     node_size=75,
#     font_weight="bold",
# )

# # 3. Display (or save) the plot
# plt.show()