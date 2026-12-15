from calculate_dp_table import calculate_dp_table
import networkx as nx
import matplotlib.pyplot as plt
from find_v1 import find_v1
import random
from calc_furthest_vertex import calc_furthest_vertex
from create_sample_network import create_sample_network 
from remove_core import remove_core



def find_v3(G):

    vertices = [n for n in G.nodes if n != "root"] # excluding root
    random_vertex = vertices[random.randint(0, len(vertices) - 1)]

    dp_table = calculate_dp_table(root=random_vertex, G=G)

    furthest_vertex = calc_furthest_vertex(G=G, dp_table=dp_table, root=random_vertex)

    return random_vertex, furthest_vertex









# G = create_sample_network()
# R, S = remove_core(G=G, k=2)

# s_comp = S[0]

# random_vertex, furthest_vertex = find_v3(G=s_comp)

# print(f"random_vertex: {random_vertex}, furthest_vertex: {furthest_vertex}")

# nx.draw(
#         G=s_comp,
#         with_labels=True,
#         node_color="lightblue",
#         node_size=75,
#         font_weight="bold",
#     )

# # 3. Display (or save) the plot
# plt.show()