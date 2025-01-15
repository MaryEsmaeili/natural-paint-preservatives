
import argparse
import pandas as pd
import umap
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import re
from rdkit.DataStructs.cDataStructs import CreateFromBitString


def args_parser():
    """Parses command-line arguments for the file path and fingerprinttype """
    parser = argparse.ArgumentParser(
        description=" Getting fingerprint file path and output file path")
    parser.add_argument('--fingerprints', type=str,
                        required=True, help="Path to fingerprint input file")
    parser.add_argument("--labels", required=True,
                        help="Path to the clustering labels CSV file")
    parser.add_argument("--neighbors", required=True,
                        help="Number of neighbors for UMAP")
    parser.add_argument("--min_dist", required=True,
                        help="Minimum distance for UMAP")
    parser.add_argument("--n_components", required=True,
                        help="Number of components for UMAP")
    parser.add_argument("--algo", required=True,
                        help="Name of clustering Algorithm name")
    parser.add_argument("--output", required=True,
                        help="Path to save the UMAP plot")
    args = parser.parse_args()
    return args


def run_umap_and_save_plot(fingerprints_file, labels_file, n_neighbors, min_dist, n_components, output_file, algorithm_name):
    """This function is used to run the umap and calll the plot funtion to save the visualisation"""
    df_fingerprints = pd.read_csv(fingerprints_file)

    # Transforming the string to rdkit ExplicitBitVec format
    finger_print = df_fingerprints['FingerPrint'].apply(
        lambda fp: CreateFromBitString(fp))
    # making the fingerprint matrix
    fingerprint_matrix = np.array([np.array(fp) for fp in finger_print])
    
    # load the clustering labels from the csv file
    labels = pd.read_csv(labels_file).iloc[:, 0]
    
    umap_model = umap.UMAP(n_neighbors=int(n_neighbors), min_dist=float(
        min_dist), n_components=int(n_components), metric='jaccard') # used the jaccard metric because data is binary
    
    umap_embedding = umap_model.fit_transform(fingerprint_matrix)
    umap_df = pd.DataFrame(umap_embedding, columns=[
                           f'UMAP{n}' for n in range(1, int(n_components)+1)])
    umap_df['Label'] = labels
    save_umap_plot(umap_df, n_neighbors, min_dist,
                   n_components, output_file, algorithm_name)


def save_umap_plot(umap_df, n_neighbors, min_dist, n_components, output_file, algorithm_name):
    """ This function is used to visualize the cluster using umap with different parameters and save it as a image"""
    n_components = int(n_components)
    if n_components == 2:
        plt.figure(figsize=(12, 10))
        sns.scatterplot(x='UMAP1', y='UMAP2', hue='Label',
                        data=umap_df, palette='tab10', s=60, alpha=0.7)
    elif n_components == 3:
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111, projection='3d')
        ax.scatter(umap_df['UMAP1'], umap_df['UMAP2'],
                   umap_df['UMAP3'], c=umap_df['Label'], cmap='Spectral', s=60)
        ax.set_xlabel('UMAP1')
        ax.set_ylabel('UMAP2')
        ax.set_zlabel('UMAP3')

    # Save the plot as an image
    plt.title(f"UMAP Visualization with {algorithm_name} clustering algorithm (n_neighbors={
              n_neighbors}, min_dist={min_dist}, n_components={n_components})")
    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()


def main():
    args = args_parser()
    fingerprints_file = args.fingerprints
    labels_file = args.labels
    n_neighbors = args.neighbors
    min_dist = args.min_dist
    n_components = args. n_components
    output_file = args.output
    algorithm_name = args.algo

    run_umap_and_save_plot(fingerprints_file, labels_file, n_neighbors,
                           min_dist, n_components, output_file, algorithm_name)


if __name__ == '__main__':
    main()
