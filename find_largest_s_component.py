from find_v3 import find_v3
from find_v4 import find_v4
from get_dfs_path import get_dfs_path





def find_largest_s_component(S):

    largest_length = -1
    selected_v3 = None 
    selected_v4 = None
    largest_s_component = None

    for s_component in S:

        random_root, v3 = find_v3(G=s_component)
        v4 = find_v4(G=s_component, v3=v3, random_root=random_root)

        path = get_dfs_path(G=s_component, start=v3, goal=v4)

        if len(path) > largest_length:

            largest_length = len(path)

            largest_s_component = s_component

            selected_v3 = v3 
            selected_v4 = v4 

    return selected_v3, selected_v4, largest_s_component