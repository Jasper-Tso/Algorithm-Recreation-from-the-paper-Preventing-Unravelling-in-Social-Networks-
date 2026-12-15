import networkx as nx
import matplotlib.pyplot as plt


iterations = [] # stores a list of graphs after each iteration of the find k kore method


def find_k_core(G, k):

    global iterations

    iterations.append(G)

    # base case where all nodes in the graph have degree >= k
    all_nodes_safe = True 
    for node, attributes in G.nodes(data=True):

        anchored = attributes.get('anchored', False)

        if len(list(G.neighbors(node))) < k and not anchored:
            all_nodes_safe = False
            break

    if all_nodes_safe == True:
        return G

    # find all vertices with degree less than 2 and remove them
    removable = []
    H = G.copy() # copy G so that there are no errors in looping and removing nodes in the code below

    for node, attributes in G.nodes(data=True):

        anchored = attributes.get('anchored', False)

        if anchored:
            continue

        if len(list(G.neighbors(node))) < k:
            removable.append(node)
            H.remove_node(node)


    return find_k_core(G=H, k=k)




def get_k_core_iterations(G, k):

    global iterations

    iterations.clear() # clear before any use

    H = find_k_core(G=G, k=k)

    return H, iterations

# G = create_sample_network()

# core = find_k_core(G=G, k=2)

# nx.draw(
#     core,
#     with_labels=True,
#     node_color="lightblue",
#     node_size=75,
#     font_weight="bold",
# )

# # 3. Display (or save) the plot
# plt.show()
