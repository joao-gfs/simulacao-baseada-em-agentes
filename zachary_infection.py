from infection_functions import Simulation
import config
import numpy as np
import igraph as ig
import sys

adj_matrix = np.loadtxt('zachary-dataset.txt', dtype=int)
g = ig.Graph.Adjacency(adj_matrix, mode="undirected")

#si = Simulation(graph=g.copy(), model_type='SI', graph_type='ZACHARY', vertex_size=30, edge_width=0.75, edge_color='rgba(0,0,0,0.5)', show_labels=True)
#si.run()

#sis = Simulation(graph=g.copy(), model_type='SIS', graph_type='ZACHARY', vertex_size=30, edge_width=0.75, edge_color='rgba(0,0,0,0.5)', show_labels=True)
#sis.run()

sir = Simulation(graph=g.copy(), model_type='SIR', graph_type='ZACHARY', vertex_size=30, edge_width=0.75, edge_color='rgba(0,0,0,0.5)', show_labels=True)
sir.run()
