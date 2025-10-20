# In your main.py file

from infection_functions import Simulation
import config
import igraph as ig
import sys

g_er = ig.Graph.Erdos_Renyi(n=config.NUM_NODES, m=config.M_ER)

#si_er_simulation = Simulation(graph=g_er.copy(), model_type='SI', graph_type='ER')
#si_er_simulation.run()

#sis_er_simulation = Simulation(graph=g_er.copy(), model_type='SIS', graph_type='ER')
#sis_er_simulation.run()

sir_simulation = Simulation(graph=g_er.copy(), model_type='SIR', graph_type='ER')
sir_simulation.run()

sys.exit(0)
g_ba = ig.Graph.Barabasi(n=config.NUM_NODES, m=config.M_BA)

si_ba_simulation = Simulation(graph=g_ba.copy(), model_type='SI', graph_type='BA')
si_ba_simulation.run()

sis_ba_simulation = Simulation(graph=g_ba.copy(), model_type='SIS', graph_type='BA')
sis_ba_simulation.run()

sir_ba_simulation = Simulation(graph=g_ba.copy(), model_type='SIR', graph_type='BA')
sir_ba_simulation.run()