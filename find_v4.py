from calculate_dp_table import calculate_dp_table
import networkx as nx
import matplotlib.pyplot as plt
from find_v1 import find_v1
import random
from calc_furthest_vertex import calc_furthest_vertex
from find_v3 import find_v3
from get_dfs_path import get_dfs_path
from create_sample_network import create_sample_network 
from remove_core import remove_core



def find_v4(G, v3, random_root):

    # path = get_dfs_path(G=G, start=v3, goal=random_root)

    dp_table = calculate_dp_table(G, root=v3)

    v4 = calc_furthest_vertex(G, dp_table=dp_table, root=v3)

    return v4







# G = create_sample_network()
# R, S = remove_core(G=G, k=2)

# s_comp = S[1]

# random_root, v3 = find_v3(G=s_comp)

# v4 = find_v4(G=s_comp, v3=v3, random_root=random_root)

# print(v3, v4)

# nx.draw(
#         G=s_comp,
#         with_labels=True,
#         node_color="lightblue",
#         node_size=75,
#         font_weight="bold",
#     )

# # 3. Display (or save) the plot
# plt.show()