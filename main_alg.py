import networkx as nx
import matplotlib.pyplot as plt
from remove_core import remove_core
from find_v1 import find_v1
from find_v2 import find_v2
from find_v3 import find_v3
from find_v4 import find_v4
from get_dfs_path import get_dfs_path
from find_largest_s_component import find_largest_s_component
from calculate_dp_table import calculate_dp_table
from create_sample_network import create_sample_network
from find_k_core import find_k_core
from itertools import combinations
import math


def place_anchors_for_remainings(G, b):

    # get nodes which are unacnchored and not part of the k core
    unanchored = []
    k_core = find_k_core(G=G, k=2)

    for node in G.nodes():
        is_anchored = G.nodes[node].get('anchored', False)
        # Check against k_core.nodes() explicitly
        if not is_anchored and node not in k_core.nodes():
            unanchored.append(node)

    # check for the case where there are no anchors to place on vertices. this will
    # typically happen if our budge is zero or the amount of un anchored vertices is zero
    b = min(b, len(unanchored))

    if b <= 0:
        return G

    # loop through all possible anchored combinations b of our leftover unanchored nodes
    combos = list(combinations(unanchored, b))
    best_graph = G.copy() 
    largest_core_size = -1

    for combination in combos:

        H = G.copy()

        # add anchors to our test H
        for node in combination:
            H.nodes[node]["anchored"] = True

        # test how well our anchor placeent was by finding the k core
        k_core = find_k_core(G=H, k=2)

        if k_core.number_of_nodes() > largest_core_size:

            largest_core_size = k_core.number_of_nodes()
            best_graph = H.copy()

    return best_graph

    


def main_alg(b, G):

    R, S = remove_core(k=2, G=G)

    while b >= 5:

        # stop looping if the leftover from remove core of R is only 1 node left (the root)
        if (R is None or R.number_of_nodes() <= 1) and not S:

            break

        # special edge case if v1 exists but v2 does not
        v1, R_dp_table = find_v1(G=R)
        CR_v1 = R_dp_table["root"]["height"]

        if R.number_of_nodes() <= 2:

            v2 = None
            CR_v2 = 0
        else:
        
            v2, contracted_dp_table = find_v2(G=R, v1=v1)
            CR_v2 = contracted_dp_table["root"]["height"]
        
        v3, v4, largest_s_component = find_largest_s_component(S=S)
        CS_v3_v4 = largest_s_component.number_of_nodes() if largest_s_component is not None else 0
        
        if CR_v1 + CR_v2 > CS_v3_v4:

            G.nodes[v1]["anchored"] = True
            b -= 1

        else:

            G.nodes[v3]["anchored"] = True
            G.nodes[v4]["anchored"] = True
            b -= 2

        print(v1, v2, v3, v4, CR_v1, CR_v2, CS_v3_v4)
        R, S = remove_core(k=2, G=G)



    final_graph = place_anchors_for_remainings(G=G, b=b)

    anchors = [node for node, data in final_graph.nodes(data=True) if data.get("anchored", False)]
    
    return final_graph, anchors





G = create_sample_network()
final_graph, anchors = main_alg(b=5, G=G)

print(f"anchors: {anchors}")

nx.draw(
    G=G,
    with_labels=True,
    node_color="lightblue",
    node_size=75,
    font_weight="bold",
    font_size=7
)

# 3. Display (or save) the plot
plt.show()