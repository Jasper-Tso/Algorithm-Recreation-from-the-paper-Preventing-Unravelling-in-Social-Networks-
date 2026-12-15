import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from matplotlib.widgets import Button
from find_k_core import find_k_core, get_k_core_iterations
import time
from main_alg import main_alg








G = nx.Graph()
pos = {}  # Stores exact (x, y) coordinates for each node
node_counter = 0
selected_node = None
mouse_down = False
temp_line = None

# Set up the Matplotlib window
fig, ax = plt.subplots(figsize=(9, 4))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)



def redraw():

    global temp_line

    """Redraws the graph canvas after every click event."""
    ax.clear()
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_title("K Core Anchor Problem Demo", fontsize=11)

    temp_line = None
    
    # Highlight the selected node in orange if one is chosen
    node_colors = ['orange' if n == selected_node else 'lightblue' for n in G.nodes()]
    
    if G.nodes():
        nx.draw(
            G, 
            pos=pos, 
            ax=ax, 
            with_labels=True, 
            node_color=node_colors, 
            node_size=600, 
            font_weight='bold',
            edge_color='gray',
            width=2
        )
    fig.canvas.draw()




def on_mouse_move(event):

    global mouse_down, temp_line
    # event.xdata is not None and event.ydata is not None
    if  selected_node in pos and mouse_down is True:

        (start_x, start_y) = pos[selected_node]

        # if we have never initialized the temp line
        if temp_line is None:

            temp_line, = ax.plot([start_x, event.xdata], [start_y, event.ydata], 
                            color='orange', linestyle='--', linewidth=2)

        # if we alreayd have initialized the temp line, change coordates
        else:
            temp_line.set_data([start_x, event.xdata], [start_y, event.ydata])

    fig.canvas.draw_idle()
            
            


def on_mouse_press(event):

    global node_counter, selected_node, mouse_down

    if event.xdata is not None and event.ydata is not None:
        mouse_down = True

    clicked_point = np.array([event.xdata, event.ydata])

    # check if the user has clicked an area that is a node
    clicked_node = None 
    for node, p in pos.items():
        if np.linalg.norm(np.array(p) - clicked_point) < 0.6:
            clicked_node = node
            selected_node = clicked_node
            break

    # if we have just clicked any where in space
    if clicked_node is None:

        new_node = f"v{node_counter}"
        node_counter += 1
        pos[new_node] = (event.xdata, event.ydata)
        G.add_node(new_node)    
        
    redraw()


def on_mouse_release(event):

    global mouse_down, selected_node, temp_line

    if event.xdata is not None and event.ydata is not None:
        clicked_point = np.array([event.xdata, event.ydata])

        # check if the user released over another node
        clicked_node = None 
        for node, p in pos.items():
            if node != selected_node and np.linalg.norm(np.array(p) - clicked_point) < 0.6:
                clicked_node = node
                break

        # if released at another node, create an edge
        if clicked_node is not None and selected_node is not None:
            G.add_edge(selected_node, clicked_node)

    # remove temporary line
    if temp_line is not None:
        temp_line.remove()
        temp_line = None

    # reset interaction states
    mouse_down = False
    selected_node = None
    
    redraw()


def show_remove_core(event):

    global G 

    final_k_core, graph_iterations = get_k_core_iterations(k=2, G=G)

    for H in graph_iterations:

        if isinstance(H, list):

            G = G.subgraph(H).copy() # Create a subgraph from those nodes
        else:
            G = H # If H is already a graph object

        redraw()

        plt.pause(2)

    print(graph_iterations)



def show_alg(event):

    global G 

    final_graph, anchors = main_alg(b=4, G=G)

    print(f"anchors: {anchors}")




# mouse events
fig.canvas.mpl_connect('button_press_event', on_mouse_press)
fig.canvas.mpl_connect('button_release_event', on_mouse_release)
fig.canvas.mpl_connect('motion_notify_event', on_mouse_move)

# show remove core button
remove_core_button_ax = fig.add_axes([0.35, 0.005, 0.2, 0.08])  # [left, bottom, width, height]
remove_core_action_button = Button(remove_core_button_ax, 'show remove core', color='lightblue', hovercolor='orange')
remove_core_action_button.on_clicked(show_remove_core)

# show alg demonstration button
alg_button_ax1 = fig.add_axes([0.65, 0.005, 0.2, 0.08])  # [left, bottom, width, height]
alg_action_button = Button(alg_button_ax1, 'demo', color='lightblue', hovercolor='orange')
alg_action_button.on_clicked(show_alg)


redraw()
plt.show()

print("Final Graph")
print(f"Nodes: {list(G.nodes())}")
print(f"Edges: {list(G.edges())}")