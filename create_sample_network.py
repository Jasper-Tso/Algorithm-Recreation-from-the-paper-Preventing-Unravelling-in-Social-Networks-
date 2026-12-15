import networkx as nx


def create_sample_network():

    G = nx.Graph()

    # edges for the core    
    core_edges = [
        ('C1', 'C2'), ('C1', 'C3'), ('C1', 'C4'), ('C1', 'C5'),
        ('C2', 'C3'), ('C2', 'C4'), ('C3', 'C4'), ('C4', 'C5')
    ]

    # branches that extend from the core
    branch_a = [('C1', 'R1'), ('R1', 'R2'), ('R2', 'R3')]
    branch_b = [('C3', 'R4'), ('R4', 'R5'), ('R4', 'R6'), ('R6', 'R7')]

    # forets which are not connected to the core
    forest_tree_1 = [('S1_A', 'S1_B'), ('S1_B', 'S1_C'), ('S1_C', 'S1_D')]
    forest_tree_2 = [('S2_Center', 'S2_X1'), ('S2_Center', 'S2_X2'), ('S2_Center', 'S2_X3')]
    
    all_edges = core_edges + branch_a + branch_b + forest_tree_1 + forest_tree_2
    G.add_edges_from(all_edges)
    
    return G