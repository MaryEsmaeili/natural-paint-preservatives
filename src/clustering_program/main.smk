configfile: "config.yaml"
rule all:
    input:
        expand("results/{clustering_algorithm}_labels_{fingerprint_type}.csv", 
               fingerprint_type=config['fingerprint_type'], 
               clustering_algorithm=config['clustering_algorithm']),
        expand("image/umap_visualization_{clustering_algorithm}_{fingerprint_type}_n_neighbors{n_neighbors}_min_dist{min_dist}_n_components{n_components}.png",
                fingerprint_type=config['fingerprint_type'],
                clustering_algorithm=config['clustering_algorithm'],
                n_neighbors=config['umap_parameter']['n_neighbors'],
                min_dist=config['umap_parameter']['min_dist'],
                n_components=config['umap_parameter']['n_components']
                )
rule preprocess:
    input:
        file_path=config['file_path']
    output:
        processed="data/processed_df_{fingerprint_type}.csv",
        fingerprint_df="data/fingerprint_df_{fingerprint_type}.csv",
        chem_prop_df="data/chem_prop_df_{fingerprint_type}.csv"
    shell:
        """
        python process_file.py --file {input.file_path} --ftype {wildcards.fingerprint_type} \
        --processed {output.processed} --fingerprint {output.fingerprint_df} --chemprop {output.chem_prop_df}

        """
rule clustering:
    input:
        fingerprints="data/processed_df_{fingerprint_type}.csv"
    output:
        labels="results/{clustering_algorithm}_labels_{fingerprint_type}.csv",
        intra_cluster_similarity_graph="clustering_validation/{clustering_algorithm}_intra_cluster_tanimoto_similarity_{fingerprint_type}.png"
    params:
        finger_print_type=lambda wildcards: wildcards.fingerprint_type,
        cls_image_dir=config['clustering_directory']  
    shell:
        """
        # Create necessary directories
        mkdir -p results clustering_validation

        # Run the Python script for clustering
        python clustering_{wildcards.clustering_algorithm}.py --input {input.fingerprints} --fingerprint_type {params.finger_print_type} \
        --output1 {output.labels} --output2 {output.intra_cluster_similarity_graph} --image_directory {params.cls_image_dir}
        """


rule umap_visualization:
    input:
        fingerprints="data/processed_df_{fingerprint_type}.csv",
        labels="results/{clustering_algorithm}_labels_{fingerprint_type}.csv"
    output:
        umap_plot="image/umap_visualization_{clustering_algorithm}_{fingerprint_type}_n_neighbors{n_neighbors}_min_dist{min_dist}_n_components{n_components}.png"
    params:
        n_neighbors=lambda wildcards: wildcards.n_neighbors,
        min_dist=lambda wildcards: wildcards.min_dist,
        n_components=lambda wildcards: wildcards.n_components,
        clustering_algorithm=lambda wildcards: wildcards.clustering_algorithm
    shell:
        """
        python umap_visualization.py --fingerprints {input.fingerprints} --labels {input.labels} --neighbors {params.n_neighbors} \
        --min_dist {params.min_dist} --n_components {params.n_components} --algo {params.clustering_algorithm} --output {output.umap_plot}
        """

