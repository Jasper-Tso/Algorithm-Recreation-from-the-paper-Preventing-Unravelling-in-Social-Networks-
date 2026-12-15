import networkx as nx
import matplotlib.pyplot as plt
from find_k_core import find_k_core
from create_sample_network import create_sample_network








def remove_core(k, G):

    core_nodes = set(find_k_core(G=G, k=k)) #set(nx.k_core(G, k).nodes())

    root = "root"

    remaining_nodes = set(G.nodes()) - core_nodes
    remaining_subgraph = G.subgraph(remaining_nodes)

    components = list(nx.connected_components(remaining_subgraph))

    R = nx.Graph()
    S = []

    # loop through all disconnected regions
    for component in components:

        component_copy = G.subgraph(component).copy()

        # check to see if any of the nodes in this component are adjacent to any of hte core nodes
        contains_core_nodes = bool(nx.node_boundary(G, core_nodes, component))

        if contains_core_nodes:

            R = nx.compose(R, component_copy)

            for node in component:

                # Check if this node has any neighbor in the k-core
                if any(neighbor in core_nodes for neighbor in G.neighbors(node)):
                    R.add_edge(root, node)  # add edge if so

        else:
            S.append(component_copy)

    return R, S



































# graph = create_sample_network()

# # draw remove core
# R, S = remove_core(k=2, G=graph)

# nx.draw(
#     G=R,
#     with_labels=True,
#     node_color="lightblue",
#     node_size=75,
#     font_weight="bold",
# )

# # 3. Display (or save) the plot
# plt.show()