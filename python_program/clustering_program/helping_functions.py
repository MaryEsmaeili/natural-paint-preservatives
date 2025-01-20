

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from rdkit.DataStructs.cDataStructs import CreateFromBitString
from rdkit.Chem import DataStructs
from rdkit.ML.Cluster import Butina
from itertools import combinations
import numpy as np


def tanimoto_similarity(fp1, fp2):
    return DataStructs.FingerprintSimilarity(fp1, fp2)

def intra_tanimoto(fps_clusters):
    """Compute Tanimoto similarity for all pairs in each cluster."""
    intra_similarity = []
    
    for cluster in fps_clusters:
        similarities = []
        # Calculate Tanimoto similarity for each pair in the cluster
        for fp1, fp2 in combinations(cluster, 2):
            similarities.append(tanimoto_similarity(fp1, fp2))
        intra_similarity.append(similarities)
    
    return intra_similarity
def plot_intra_cluster_similarity(intra_sim, outputfile):
    
    fig, ax = plt.subplots(figsize=(10, 5))
    cluster_index = list(range(len(intra_sim)))  
    ax.set_xlabel("Cluster index")
    ax.set_ylabel("Similarity")
    ax.set_xticks(cluster_index)
    ax.set_xticklabels(cluster_index)
    ax.set_yticks(np.arange(0.1, 1.0, 0.1))
    ax.set_title("Intra-cluster Tanimoto similarity", fontsize=13)
    r = ax.violinplot(intra_sim, cluster_index, showmeans=True, showmedians=True, showextrema=False)

    # setting colors for bar
    r["cmeans"].set_color("red")  
    for partname, part in r.items():
        if partname == 'cmedians':
            part.set_color('blue')  

    # Adding legend
    mean_line = Line2D([0], [0], color='red', lw=2, label='Mean')
    median_line = Line2D([0], [0], color='blue', lw=2, label='Median')
    ax.legend(handles=[mean_line, median_line], loc='upper right')
    plt.savefig(outputfile, dpi=300, bbox_inches='tight')
    
