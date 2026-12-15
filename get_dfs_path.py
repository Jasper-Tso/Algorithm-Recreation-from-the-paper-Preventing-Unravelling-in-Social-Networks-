import networkx as nx






def get_dfs_path(G, start, goal):

    predecessors = nx.dfs_predecessors(G, source=goal)

    path = [start]
    current_vertex = start 

    while current_vertex != goal:

        current_vertex = predecessors[current_vertex]
        path.append(current_vertex)

    return path