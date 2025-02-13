# Snakemake workflow  to cluster compounds based on structural similarity

This repository contains a Snakemake workflow for clustering and visualizing chemical compounds using clustering algorithms such as Butina and Agglomerative clustering, as well as UMAP visualization. The Tanimoto distance matrix is used in the workflow to determine compound similarities. Additionally, intra-cluster Tanimoto similarities are used to validate the clustering results to see how meaningful the clusters are.

## Files and Directories
### Configuration Files
- **config.yaml** - Configuration file specifying dataset paths, clustering algorithm names, fingerprint types, and parameters for UMAP.
### Python Files
- **clustering_Agglomerative.py** - Performs Agglomerative clustering, validates the clusters, and saves the results.
- **clustering_Butina.py** - Performs Butina clustering, validates the clusters, and saves the results.
- **helping_functions.py** - Contains utility functions used throughout the workflow.
- **merge_results.py** - Merges clustering results from multiple sources and saves the combined results into a CSV file.
- **preprocessing_class.py** -  Handles preprocessing tasks such as generating different types of fingerprints, adding molecular descriptors, and other data transformations.
- **process_file.py** -  Script that utilizes the Preprocessing class to process input files, generate molecular fingerprints, and calculate chemical properties.
- **umap_visualization.py** - Generates visualizations of clustering results using UMAP with varying parameters to identify the best configuration for optimal clustering.

### Visualization & Documentation
- **dag.pdf** - Directed Acyclic Graph representation of the workflow.
- **dendogram.png** - Dendrogram visualization of Agglomerative clustering results.
- **rule_graph.pdf** - Snakemake rule graph representation.
- 
### Directories
- **clustering_image/Butina/**  - Stores images of Butina clustering results for different fingerprint types.
- **clustering_validation/** - Contains intra-cluster validation plots for different clustering algorithms.
- **image/** - Stores UMAP plots visualizing clustering results.

## Installation Instructions
1. **Clone the Repository and Set Up Dependencies**: Follow [these instructions](https://github.com/eshita53/Discovering-natural-compounds-for-paint-preservation-through-pubMed-mining?tab=readme-ov-file#installation-instructions)) to clone the repository and set up the dependencies.
2. **Set Up Configuration**:
   - Edit the **`config.yaml`** file to specify the dataset path and other parameters.
  
## Rule graph of the workflow
This is the rule graph of the  project. As the workflow include a lot of parameter, dag becomes so complex. That;s why showing this rule graph to easily understand the workflow
![image](https://github.com/eshita53/Discovering-natural-compounds-for-paint-preservation-through-pubMed-mining/blob/main/src/clustering_program/rule.pdf)

## Running the workflow
To run the workflow with all the cores,use this command
``` bash
snakemake -s main.smk --cores all
```
## Visualizing the Workflow
To generate the rule graph:
``` bash
snakemake -s main.smk --rulegraph | dot -Tpdf > rule_graph.pdf
```
To generate the DAG of the workflow:

``` bash
snakemake -s main.smk --dag | dot -Tpdf > dag.pdf
```

![image](https://github.com/eshita53/Discovering-natural-compounds-for-paint-preservation-through-pubMed-mining/blob/main/src/workflow_diagram/workflow_diagram.png)
