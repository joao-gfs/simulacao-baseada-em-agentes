import os
import csv
import random
import igraph as ig
import matplotlib.pyplot as plt
from config import PLOT_LAYOUT, STATUS_COLORS, INFECTION_PROB, TIMESTEPS, RECOVERY_PROB

def get_colors(vs):
    return [STATUS_COLORS[v['status']] for v in vs]

class Simulation:
    # MODIFIED: Added new parameters to __init__ with default values
    def __init__(self, graph, model_type, graph_type, 
                 vertex_size=10, 
                 edge_width=0.3, 
                 edge_color='rgba(0,0,0,0.1)',
                 show_labels=False):
        """Initializes the simulation."""
        self.graph = graph
        self.model_type = model_type
        self.graph_type = graph_type
        
        self.plot_vertex_size = vertex_size
        self.plot_edge_width = edge_width
        self.plot_show_labels = show_labels
        self.edge_color = edge_color
        
        self.layout = self.graph.layout(PLOT_LAYOUT)
        
        self.graph.vs['status'] = 'S'
        self.graph.vs[random.randint(0, self.graph.vcount() - 1)]['status'] = 'I'

        csv_dir = os.path.join('output_data', self.model_type, self.graph_type)
        os.makedirs(csv_dir, exist_ok=True)
        csv_filename = f'{self.model_type}_{self.graph_type}_results.csv'
        self.csv_filepath = os.path.join(csv_dir, csv_filename)
        
        self.csv_file = open(self.csv_filepath, 'w', newline='')
        self.csv_writer = csv.writer(self.csv_file)
        
        self.csv_writer.writerow(['step', 'susceptible', 'infected', 'recovered'])

    def plot(self, t):
        """Plots the current state of the graph."""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        colors = get_colors(self.graph.vs)
        
        plot_kwargs = {
            'target': ax,
            'layout': self.layout,
            'vertex_color': colors,
            'vertex_frame_color': colors,
            'vertex_size': self.plot_vertex_size,   
            'edge_width': self.plot_edge_width,
            'edge_color': self.edge_color
        }
        
        if self.plot_show_labels:
            plot_kwargs['vertex_label'] = [str(v.index) for v in self.graph.vs]
            plot_kwargs['vertex_label_size'] = self.plot_vertex_size / 2 
            plot_kwargs['vertex_label_color'] = 'black'
            
        ig.plot(
            self.graph,
            **plot_kwargs
        )
        
        ax.set_title(f'{self.graph_type} - {self.model_type} t={t}', fontsize=12)
        
        filename = f'{self.model_type}_{self.graph_type}_t_{t}.png'
        full_path = os.path.join('output_data', self.model_type,self.graph_type, filename)
        
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        
        plt.savefig(full_path)
        plt.close(fig)

    def _log_step(self, t):
        """Counts agents in each state and writes to the CSV file."""
        s_count = len(self.graph.vs.select(status_eq='S'))
        i_count = len(self.graph.vs.select(status_eq='I'))
        r_count = len(self.graph.vs.select(status_eq='R'))
    
        self.csv_writer.writerow([t, s_count, i_count, r_count])

    def run(self):
        """Runs the entire simulation from start to finish."""
        self.plot(0)
        self._log_step(0)

        for t in range(1, TIMESTEPS):
            if self.model_type == 'SI':
                self._step_si()
            elif self.model_type == 'SIS':
                self._step_sis()
            elif self.model_type == 'SIR':
                self._step_sir()
            
            self.plot(t)
            self._log_step(t)

        self.csv_file.close()

        print(f'Simulação {self.model_type} - {self.graph_type} finalizada.')

    def _step_si(self):
        nodes_to_infect = []
        for node in self.graph.vs:
            if node['status'] == 'I':
                for neighbor in node.neighbors():
                    if neighbor['status'] == 'S' and neighbor.index not in nodes_to_infect:
                        if random.random() < INFECTION_PROB:
                            nodes_to_infect.append(neighbor.index)

        for node_id in nodes_to_infect:
            self.graph.vs[node_id]['status'] = 'I'

    def _step_sis(self):
        nodes_to_infect = []
        nodes_to_recover = []
        for node in self.graph.vs:
            if node['status'] == 'I':
                if random.random() < RECOVERY_PROB:
                    nodes_to_recover.append(node.index)
                else:
                    for neighbor in node.neighbors():
                        if neighbor['status'] == 'S' and neighbor.index not in nodes_to_infect:
                            if random.random() < INFECTION_PROB:
                                nodes_to_infect.append(neighbor.index)
        
        for node_id in nodes_to_recover: self.graph.vs[node_id]['status'] = 'S'
        for node_id in nodes_to_infect: self.graph.vs[node_id]['status'] = 'I'

    def _step_sir(self):
        nodes_to_infect = []
        nodes_to_recover = []
        for node in self.graph.vs:
            if node['status'] == 'I':
                if random.random() < RECOVERY_PROB:
                    nodes_to_recover.append(node.index)
                else:
                    for neighbor in node.neighbors():
                        if neighbor['status'] == 'S' and neighbor.index not in nodes_to_infect:
                            if random.random() < INFECTION_PROB:
                                nodes_to_infect.append(neighbor.index)
        
        for node_id in nodes_to_recover: self.graph.vs[node_id]['status'] = 'R'
        for node_id in nodes_to_infect: self.graph.vs[node_id]['status'] = 'I'