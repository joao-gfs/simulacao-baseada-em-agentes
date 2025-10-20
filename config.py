import os

# Graph constants
NUM_NODES = 500
TIMESTEPS = 50
INFECTION_PROB = 0.2
RECOVERY_PROB = 0.1
INITIAL_INFECTED = 1

M_BA = 2 # Numero médio de arestas de saida de cada nó
M_ER = NUM_NODES * M_BA # Número total de arestas (funcao vai extrair o p a partir disso)

# Plot constants
PLOT_LAYOUT = 'dh'
STATUS_COLORS = {'S': "#008CFF63", 'I': '#d9534f', 'R': '#5cb85c'} # Blue, Red, Green

OUTPUT_FOLDER = 'output_data'
PLOT_FOLDER = os.path.join(OUTPUT_FOLDER, 'plots')
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(PLOT_FOLDER, exist_ok=True)