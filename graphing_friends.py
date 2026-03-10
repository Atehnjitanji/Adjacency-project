from __future__ import division
from pylab import *
import random as rnd
import networkx as nx
from person_adj import *


rcParams['figure.figsize'] = 12, 12 

def draw_graph(graph, labels=None, 
               node_size=1600, node_color='blue', node_alpha=0.3,
               node_text_size=12,
               edge_color='blue', edge_alpha=0.3, edge_tickness=1,
               edge_text_pos=0.3,
               text_font='sans-serif'):
    """ 
    Based on: https://courses.grainger.illinois.edu/ece398bd/sp2016/lab6.html and
    https://www.udacity.com/wiki/creating-network-graphs-with-python
    We describe a graph as a list enumerating all edges.
    Ex: graph = [(1,2), (2,3)] represents a graph with 2 edges - (node1 - node2) and (node2 - node3)
    """
    # create networkx graph
    G=nx.Graph()
    # add edges
    for edge in graph:
        G.add_edge(edge[0], edge[1])
    graph_pos=nx.shell_layout(G)
    # draw graph
    nx.draw_networkx_nodes(G,graph_pos,node_size=node_size, 
                           alpha=node_alpha, node_color=node_color)
    nx.draw_networkx_edges(G,graph_pos,width=edge_tickness,
                           alpha=edge_alpha,edge_color=edge_color)
    nx.draw_networkx_labels(G, graph_pos,font_size=node_text_size,
                            font_family=text_font)
    # show graph
    plt.show()
    
class Person():
    def __init__(self, firstname, lastname):
        self.first_name = firstname
        self.last_name = lastname
        self.id = random.randint(1000,9999)
        self.num_friends = 0
    def full_name(self):
        return_str = (f"{self.first_name} {self.last_name}")
        return return_str
    def __str__(self):
        return_str = (f"{self.full_name()} ({self.id})")
        return return_str
    def update_friends(self):
        self.num_friends += 1

def build_adj(data):
    adj_dict = dict()
    for node in data:
        a = node[0]
        b = node[1]
        if a in adj_dict:
            adj_dict[a].append(b)
        else:
            adj_dict[a] = [b]
        if b in adj_dict:
            adj_dict[b].append(a)
        else:
            adj_dict[b] = [a]
        a.update_friends()
        b.update_friends()
    return adj_dict   

def display_adj(adj_dict):
    for key, val in adj_dict.items():
        print(f"{key.id}: {key.full_name()}, number of friends: {key.num_friends} ")
        for i in val:
            print(f"  {i}")

if __name__ == '__main__':
    p1 = Person("Anita", "Racinez")
    p2 = Person("Clem", "Jameson")
    p3 = Person("Lars", "Eriksson")
    p4 = Person("Jed", "Jones")
    data = [(p1, p2), (p2, p3), (p1, p4), (p2, p4)]
    draw_graph(data)
