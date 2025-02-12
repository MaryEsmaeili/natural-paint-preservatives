
import numpy as np
from rdkit import Chem
from rdkit.Chem import DataStructs
from rdkit.ML.Cluster import Butina
import argparse
import pandas as pd
from rdkit.DataStructs.cDataStructs import CreateFromBitString
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from helping_functions import *
from rdkit.Chem import Draw
import os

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

class ButinaClustering():
    
    def __init__(self, finger_print_data, similarity_threshold=0.7):
        self.finger_print_data = finger_print_data
        self.similarity_threshold=similarity_threshold
        self.clusters_ = None
        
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
        return dissimilarity_matrix

    def clustering(self):
        print(self.finger_print_data)
        distance_matrix = ButinaClustering.tanimoto_distance_matrix(self.finger_print_data)
        cluster = Butina.ClusterData(distance_matrix, len(self.finger_print_data), self.similarity_threshold, isDistData=True)
        self.clusters_ = sorted(cluster, key=len, reverse=True)
        
        num_clust1 = sum(1 for c in self.clusters_ if len(c) ==1)
        num_clust2 = sum(1 for c in self.clusters_ if len(c) >5)
        num_clust3 = sum(1 for c in self.clusters_ if len(c) >25)
        num_clust4 = sum(1 for c in self.clusters_ if len(c) > 25)
        num_clust5 = sum(1 for c in self.clusters_ if len(c) >100)
        print(f'Number of clusters {len(self.clusters_)}')
        print(f'cluster with only 1 compounds  {num_clust1}')
        print(f'cluster with more than  5 compounds  {num_clust2}')
        print(f'cluster with more than 25 compounds  {num_clust3}')
        print(f'cluster with more than 100 compounds  {num_clust4}')
        print(self.clusters_)
        return self
    
    def get_cluster_labels(self):
        labels = np.zeros(len(self.finger_print_data), dtype=int) -1
        for cluster_id, cluster in enumerate(self.clusters_):
            # print(cluster)
            for index in cluster:
                # print(cluster_id)
                labels[index] = cluster_id
        # print(labels)
        return labels
    
def main():
    args = args_parser()
    file_path = args.input
    processed_df = pd.read_csv(file_path, sep= ',')
    print(args.output2)
    
    # Transforming the string to rdkit ExplicitBitVec format
    finger_print = processed_df['FingerPrint'].apply(lambda fp: CreateFromBitString(fp))

    butina_clustering = ButinaClustering(finger_print, similarity_threshold=0.87)
    butina_clustering.clustering()
    labels = butina_clustering.get_cluster_labels()

    # Group fingerprints by their cluster labels
    clustered_fps = [[] for _ in range(len(np.unique(labels)))]
    
    for i, label in enumerate(labels):
        clustered_fps[label].append(finger_print[i])
        
    # Computing intra-cluster Tanimoto similarities
    intra_sim = intra_tanimoto(clustered_fps)

    avg_sim = [np.mean(sim) for sim in intra_sim if len(sim)>0]
    # excluding cluster consist of two molecules
    intra_sim= [x for x in intra_sim if len(x) >1]
    print(f" {args.fingerprint_type} fingerprint avergae intra similarity: {np.mean(avg_sim)}")
    plot_intra_cluster_similarity(intra_sim, args.output2)
    
    # save the cluster labels
    pd.DataFrame({'cluster': labels}).to_csv(args.output1, index = False)
    directory = f"{args.image_directory}/Butina/"
    if not os.path.exists(directory):
        os.makedirs(directory)
    #saving cluster_image
    
    compounds = processed_df['Canonical SMILES'].apply(Chem.MolFromSmiles)
    compound_name = processed_df['Compound Name']
    for cluster_id, cluster in enumerate(butina_clustering.clusters_):
        molecules = [compounds[i] for i in cluster]
        legends = [str(compound_name[i]) for i in cluster]
        # Generate and display the grid image for the cluster
        img= Draw.MolsToGridImage(molecules, legends=legends, molsPerRow=5, returnPNG=False)
        img.save(f"{directory}/{args.fingerprint_type}_cluster_{cluster_id}.png")

if __name__==  '__main__':
    main()  
