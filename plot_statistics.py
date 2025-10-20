import os
import config
import pandas as pd
import matplotlib.pyplot as plt

SI_ER_PATH = os.path.join(config.OUTPUT_FOLDER, 'SI', 'ER', 'SI_ER_results.csv')
SIR_ER_PATH = os.path.join(config.OUTPUT_FOLDER, 'SIR', 'ER', 'SIR_ER_results.csv')
SIS_ER_PATH = os.path.join(config.OUTPUT_FOLDER, 'SIS', 'ER', 'SIS_ER_results.csv')

SI_BA_PATH = os.path.join(config.OUTPUT_FOLDER, 'SI', 'BA', 'SI_BA_results.csv')
SIR_BA_PATH = os.path.join(config.OUTPUT_FOLDER, 'SIR', 'BA', 'SIR_BA_results.csv')
SIS_BA_PATH = os.path.join(config.OUTPUT_FOLDER, 'SIS', 'BA', 'SIS_BA_results.csv')

si_er_df = pd.read_csv(SI_ER_PATH)
sir_er_df = pd.read_csv(SIR_ER_PATH)
sis_er_df = pd.read_csv(SIS_ER_PATH)

si_ba_df = pd.read_csv(SI_BA_PATH)
sir_ba_df = pd.read_csv(SIR_BA_PATH)
sis_ba_df = pd.read_csv(SIS_BA_PATH)


def plot_networks_apart():
    plt.style.use('seaborn-v0_8-whitegrid')

    fig_er, ax_er = plt.subplots(figsize=(16,7), sharey=True)

    ax_er.plot(si_er_df['step'], si_er_df['infected'], label='SI', color='#f0ad4e', linewidth=2.5)
    ax_er.plot(sis_er_df['step'], sis_er_df['infected'], label='SIS', color='#d9534f', linewidth=2.5)
    ax_er.plot(sir_er_df['step'], sir_er_df['infected'], label='SIR', color='#5bc0de', linewidth=2.5)

    ax_er.set_title('Evolução de Infecção Rede Erdős-Rényi', fontsize=16, weight='bold')
    ax_er.set_xlabel('Passos', fontsize=14)
    ax_er.set_ylabel('Número de infectados', fontsize=14)
    ax_er.legend(fontsize=12, bbox_to_anchor=(1, 1), loc='upper left')
    ax_er.tick_params(axis='both', which='major', labelsize=12)
    ax_er.set_ylim(bottom=0)

    er_plot_path = os.path.join(config.PLOT_FOLDER, 'er_evolution.png')
    fig_er.savefig(er_plot_path)

    fig_ba, ax_ba = plt.subplots(figsize=(16,7), sharey=True)


    ax_ba.plot(si_ba_df['step'], si_ba_df['infected'], label='SI', color='#f0ad4e', linewidth=2.5)
    ax_ba.plot(sis_ba_df['step'], sis_ba_df['infected'], label='SIS', color='#d9534f', linewidth=2.5)
    ax_ba.plot(sir_ba_df['step'], sir_ba_df['infected'], label='SIR', color='#5bc0de', linewidth=2.5)

    ax_ba.set_title('Evolução de Infecção Rede Barabási-Albert', fontsize=16, weight='bold')
    ax_ba.set_xlabel('Passos', fontsize=14)
    ax_ba.set_ylabel('Número de infectados', fontsize=14)
    ax_ba.legend(fontsize=12, bbox_to_anchor=(1, 1), loc='upper left')
    ax_ba.tick_params(axis='both', which='major', labelsize=12)
    ax_ba.set_ylim(bottom=0)

    ba_plot_path = os.path.join(config.PLOT_FOLDER, 'ba_evolution.png')
    fig_ba.savefig(ba_plot_path)

def plot_networks_together():
    plt.style.use('seaborn-v0_8-whitegrid')

    fig, ax = plt.subplots(figsize=(16,7), sharey=True)

    ax.plot(si_er_df['step'], si_er_df['infected'], label='SI ER', color='#f0ad4e', linewidth=2.5)
    ax.plot(sis_er_df['step'], sis_er_df['infected'], label='SIS ER', color='#d9534f', linewidth=2.5)
    ax.plot(sir_er_df['step'], sir_er_df['infected'], label='SIR ER', color='#5bc0de', linewidth=2.5)

    ax.plot(si_ba_df['step'], si_ba_df['infected'], label='SI BA', color='#f0ad4e', linestyle='--', linewidth=2.5)
    ax.plot(sis_ba_df['step'], sis_ba_df['infected'], label='SIS BA', color='#d9534f', linestyle='--', linewidth=2.5)
    ax.plot(sir_ba_df['step'], sir_ba_df['infected'], label='SIR BA', color='#5bc0de', linestyle='--', linewidth=2.5)

    ax.set_title('Evolução da Infecção em todas as Redes', fontsize=16, weight='bold')
    ax.set_xlabel('Passos', fontsize=14)
    ax.set_ylabel('Número de infectados', fontsize=14)
    ax.legend(fontsize=12, bbox_to_anchor=(1, 1), loc='upper left')
    ax.tick_params(axis='both', which='major', labelsize=12)
    ax.set_ylim(bottom=0)

    both_plot_path = os.path.join(config.PLOT_FOLDER, 'both_evolution.png')
    fig.savefig(both_plot_path)

if __name__ == '__main__':
    plot_networks_apart()
    plot_networks_together()