
import numpy as np
from rdkit import Chem
from rdkit.Chem import DataStructs
from sklearn.cluster import AgglomerativeClustering
import argparse
import pandas as pd
from rdkit.DataStructs.cDataStructs import CreateFromBitString
from scipy.spatial.distance import squareform
from scipy.cluster.hierarchy import dendrogram, linkage
import matplotlib.pyplot as plt 
from helping_functions import *
import os
from rdkit.Chem import Draw


def args_parser():
    """Parses command-line arguments for the file path and fingerprinttype """
    parser = argparse.ArgumentParser(
        description=" Getting fingerprint file path and output file path")
    parser.add_argument('--input', type=str, required=True, help= "Path to fingerprint input file")
    parser.add_argument('--output1', type=str, required=True, help="Path to save the output cluster label")
    parser.add_argument('--output2', type=str, required=True, help="Path to save the inter cluster tanimoto similarity graph")
    parser.add_argument('--fingerprint_type', type=str, required=True, help="Fingerprint type")
    parser.add_argument('--image_directory', type=str, required=True, help="Clustering image directory path")
    args = parser.parse_args()
    return args


class Agglomerative():
    
    def __init__(self, finger_print_data, distance_threshold=0.2):
        self.finger_print_data = finger_print_data
        self.distance_threshold=distance_threshold
        self.clusters_label = None
        
    @staticmethod
    def tanimoto_distance_matrix(fp_list):
        """Calculate distance matrix for fingerprint list"""
        dissimilarity_matrix = []
        # we are skipping the first and last items in the list
        # because we don't need to compare them against themselves        
        for i in range(1, len(fp_list)):
            similarities = DataStructs.BulkTanimotoSimilarity(fp_list[i], fp_list[:i])
            # Since we need a distance matrix, calculate 1-x for every element in similarity matrix
            dissimilarity_matrix.extend([1 - x for x in similarities])
        return squareform(dissimilarity_matrix)

    def clustering(self):
        print(self.finger_print_data)
        distance_matrix = Agglomerative.tanimoto_distance_matrix(self.finger_print_data)
        print(distance_matrix)
        
        model = AgglomerativeClustering(metric='precomputed', n_clusters=None, linkage='average', distance_threshold=self.distance_threshold)
        self.clusters_label = model.fit_predict(distance_matrix)
        self.save_cluster_img(distance_matrix)
        return self
    
    def save_cluster_img(self, distance_matrix):
        linkage_matrix = linkage(distance_matrix)
        plt.figure(figsize=(10,7))
        dendrogram(linkage_matrix)
        plt.savefig('dendogram.png', dpi=300, bbox_inches="tight")
        plt.close()
        
def main():
    args = args_parser()
    file_path = args.input
    processed_df = pd.read_csv(file_path, sep= ',')
    
    # Transforming the string to rdkit ExplicitBitVec format
    finger_print = processed_df['FingerPrint'].apply(lambda fp: CreateFromBitString(fp))
    print(finger_print)
    
    agglomerative_clustering =Agglomerative(finger_print, distance_threshold=0.87)
    agglomerative_clustering.clustering()
    labels= agglomerative_clustering.clusters_label
    
    clustered_fps = [[] for _ in range(len(np.unique(labels)))]
    
    for i, label in enumerate(labels):
        clustered_fps[label].append(finger_print[i])
    # Computing intra-cluster Tanimoto similarities
    intra_sim = intra_tanimoto(clustered_fps)
    # excluding cluster consist of two molecules
    intra_sim= [x for x in intra_sim if len(x) >1]
    plot_intra_cluster_similarity(intra_sim, args.output2)
    # save the cluster labels
    pd.DataFrame({'cluster': labels}).to_csv(args.output1, index = False)

    #saving cluster_image
    # compounds = processed_df['Canonical SMILES'].apply(Chem.MolFromSmiles)
    # print(compounds)
    # for cluster_id, cluster in enumerate(agglomerative_clustering.clusters_label):
    #     molecules = [compounds[i] for i in cluster]
    #     legends = [str(compounds[i]) for i in cluster]
    #     # Generate and display the grid image for the cluster
    #     img= Draw.MolsToGridImage(molecules, legends=legends, molsPerRow=5, returnPNG=False)
    #     img.save(f"{directory}/{args.fingerprint_type}{cluster_id}.png")
    
    
if __name__==  '__main__':
    main()  
