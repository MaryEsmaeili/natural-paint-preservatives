# Snakemake workflow  to cluster compounds based on structural similarity

This repository contains a Snakemake workflow for clustering and visualizing chemical compounds using clustering algorithms such as Butina and Agglomerative clustering, as well as UMAP visualization. The Tanimoto distance matrix is used in the workflow to determine compound similarities. Additionally, intra-cluster Tanimoto similarities are used to validate the clustering results to see how meaningful the clusters are.

