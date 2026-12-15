from calculate_dp_table import calculate_dp_table
import networkx as nx
import matplotlib.pyplot as plt
from calc_furthest_vertex import calc_furthest_vertex
import json
import pandas as pd
from create_sample_network import create_sample_network
from remove_core import remove_core




def find_v1(G):

    dp_table = calculate_dp_table(G, root="root")

    v1 = None

    furthest_vertex = calc_furthest_vertex(G=G, dp_table=dp_table, root="root")

    v1 = furthest_vertex

    return v1, dp_table







# G = create_sample_network()
# R, S = remove_core(G=G, k=2)

# v1, dp_table = find_v1(G=R)
# print(v1)

# df = pd.DataFrame(dp_table)
# print(df)

# nx.draw(
#     G=G,
#     with_labels=True,
#     node_color="lightblue",
#     node_size=75,
#     font_weight="bold",
# )

# # 3. Display (or save) the plot
# plt.show()