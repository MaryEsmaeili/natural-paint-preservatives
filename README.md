# Discovering natural-compounds-for paint preservations through Pubmed Mining
## Project Overview
The increasing demand for environmentally sustainable solutions has highlighted the need for
natural antimicrobial preservatives in waterborne paints. This study presents a systematic
approach to identify potential natural compounds for paint preservation using computational
methods. 

## My contribution

This was a group project with Eshita ([eshita53](https://github.com/eshita53)) for paint preservation research. The original repository is Eshita's; this copy keeps the full shared history. Eshita built the PubMed/Tenwise mining, the filtering steps, the compound clustering workflow, and the final pipeline.

My parts, as shown in the commit history (Oct 2024 to Jan 2025):

- **PubChem enrichment.** I wrote the step that looks up each extracted compound in PubChem (PubChemPy and the PUG REST API), resolves synonyms, finds CAS numbers with checksum validation and retries, and collects molecular formula, weight, SMILES and other descriptors. Eshita later refactored it into `src/add_compound_properties_pubchem.py`.
- **Natural-compound identification.** I proposed using ChemBERTa after reading the literature and wrote the first version of `HuggingFace.py`: RDKit SMILES standardisation, matching against the COCONUT natural-products database, and a ChemBERTa-based check. Eshita cleaned it up and integrated it into the pipeline.
- **Early data preparation.** Building and cleaning the first compound lists with their chemical properties.

## Files and Directories
### Configuration Files
- **`application.json`**: This key configuration file allows you to specify various settings, dataset path, and parameters for the pipeline, enabling customization of data processing, filtering, and storage. The configuration includes details such as:
- **`api_key`**: The API key used to authenticate requests to the Tenwise API.
- **`base_url`**: Specifies the base URL for the Tenwise API endpoint.
- **`refer_url`**: Provides the reference URL for the Tenwise API, used for making queries.
- **`vocab`**: A list of ontology codes that define the vocabulary for the data extraction process.
- **`interested_bacteria_list`**: A list of bacteria taxonomic IDs that are commonly associated with paint degradation.
- **`concept_id`**: A list of concept IDs representing antimicrobial concepts that will be used in filtering the data.
- **`new_search_word`**: A list of search terms related to antimicrobial compounds, including "antimicrobic", "anti-microbial", "fungicidal agent", and others.
- **`output_file`**: The path to the file where the initial list of compounds is saved.
- **`compound_with_properties`**: Specifies the file path where compound properties are stored.
- **`compound_with_chem_properties`**: Defines the file path for saving compound chemical properties after extracting from PubChem.
- **`eu_biocide`**: The path to the EU biocide list in Excel format.
- **`coconut_url`**: URL to access the Coconut Natural Products database.
- **`email`**: The email address associated with the coconut database account.
- **`password`**: The password associated with the with the coconut database account.
- **`nl_biocide`**: The path to the Dutch biocide list in text format.
- **`coconut_database_file`**: Path to the Coconut Natural Products database file (compressed CSV format).
- **`coconut_database_output_file`**: The directory where processed Coconut database output files are saved.
- **`pmid_clf`**: File path for saving PubMed classification data.
-  **`scraped_sugar_list`**: The file path where the list of sugar-related compounds, scraped from external sources, is stored. The data will be saved in CSV format for further processing.
- **`hazzardous_chem`**: The file path for the hazardous chemical data, used for hazardous chemical filtering.
- **`antifungal_agent`**: The file path for antifungal agent and medicine datasets.
- **`coconut_csv_hugging_face`**: The path to the Coconut CSV file used in the chemBERTA model for finding natural compounds from filtered data.
- **`hazzardous_filtereation`**: Specifies the path for the file that stores the data after filtering for hazardous chemicals.
- **`antifungal_filteration`**: Defines the path for the file after antifungal agent filtering.
- **`sugar_compound_filteration`**: The file path for storing data after sugar-related compounds have been filtered.
- **`natural_compound_output_file`**: The output file path for the list of natural compounds after processing.
- **`functional_group`**: The file where the data with functional groups for compounds is stored.
- **`merged_dataset`**: The file path where the dataset of natural compounds is merged with additional properties, such as chemical and biological attributes. The final processed dataset is saved at this location for further compound selection.
  
### Python Files
- **`HuggingFace.py`**: Identifies natural compounds after filtration using the ChemBERTa model.
- **`add_compound_properties_pubchem.py`**: Retrieves and integrates compound properties from PubChem. 
- **`antifungal_agent_finteration.py`**: Filters compounds based on antifungal agent datasets.
- **`api_call_functions.py`**: Contains functions for making API requests to Tenwise API.  
- **`biocide_filterations.py`**: Filters compounds based on EU and NL biocide list.  
- **`california_hazzard_comp_filteration.py`**: Filters out hazardous compounds based on datasets from the California Office of Environmental Health Hazard Assessment. 
- **`cluster_antimicrobial.ipynb`**: Jupyter Notebook for clustering antimicrobial compounds based on similarity.  
- **`coconut_database.py`**: Checks whether a compound is listed in the Coconut Natural Products database.
- **`create_antimicrobial.py`**: Generates a refined dataset of antimicrobial compounds.  
- **`data_filteration.py`**: Applies specific criteria to filter the initial dataset  
- **`data_formatting.py`**: Formats and standardizes the API result structure for downstream processing.  
- **`finding_compound.py`**: Extracts compounds from PubMed using the Tenwise API to create the initial dataset.  
- **`finding_functional_group.py`**: Identifies and categorizes functional groups in the compounds.  
- **`merge_data_with_hugging_face.py`**: Merges extracted compound data with ChemBERTa-predicted natural compounds. 
- **`plot_data.py`**: Generates visualizations to display compound distribution and results from each filtration step. 
- **`required_functions.py`**: Contains utility functions used throughout the project.  
- **`result_analysis.ipynb`**: Jupyter Notebook for selecting the final results of compound selection.  
- **`session.py`**: Manages session handling for API interactions.  
- **`sugar_compound_filteration.py`**: Filters out sugar-related compounds from the dataset.  
- **`sugar_list_scrap.py`**: Scrapes a list of common sugar-related compounds from external sources.  


### Scripts
- **`run.sh`**: A bash script to run the entire application. Ensure it’s executable before running.
### Image
- **`compounds_after_filteration.png`**: Visualization showing compound distribution after filtration steps.
### Directories
- **clustering_program**: Contains a workflow management program for executing the clustering process.

## Installation Instructions
### 1. Clone the Repository and Set Up Dependencies: 
Follow the below steps  to clone the repository and set up the dependencies.

#### Clone the repository:
Using the following command clone the repository.
```bash
git clone https://github.com/MaryEsmaeili/natural-paint-preservatives
```
#### Navigate to the project directory:
Then go to the folder that contains the repository contents.
```bash
cd natural-paint-preservatives
```
#### Set up the environment (using Conda):
The next step is to configure your environment. The Conda package manager is used in this tutorial. Please ensure that Conda or Miniconda are properly installed and configured on your system. Run the following command inside the folder to create the environment:
```bash
conda env create -f environment.yml
```
#### Activate the environment:
Use the following command to activate the environment.
```bash
conda activate paint
```
Note: Always ensure the environment is activated before executing any script.

### 2. Set Up Configuration: 
   - Edit the **`application.json`** file to specify your dataset path and output directories.
### 3. Make Script Executable: 
   - If not already executable, run the following command to make it executable.
```bash
chmod +x run.sh
```
## Project Working Process
# Project Overview

This project extracts compounds from PubMed using the **Tenwise API** ([Tenwise API, 2025](https://apimlqv2.tenwiseservice.nl/html/)), applies filtration to narrow down the list, uses **ChemBERTa** for finding natural compounds, and applies some criteria to select compounds that are natural and have antimicrobial properties. The diagram below outlines the overall workflow.


![image](https://github.com/MaryEsmaeili/natural-paint-preservatives/blob/main/src/workflow_diagram/workflow_diagram.png)




## Running the Application
### Automatic execution
Run the following command to start the application: 
```bash
./run.sh
```
### Manual Execution
The following is the recommended order of execution for the pipeline. Each step depends on the output of previous scripts, so it is important to follow this sequence to ensure that the data flows correctly through the process:
```bash
python finding_compound.py 
python add_compound_properties_pubchem.py
python data_combining.py
python sugar_list_scrap.py
python california_hazzard_comp_filteration.py
python antifungal_agent_finteration.py
python sugar_compound_filteration.py 
python finding_functional_group.py
python HuggingFace.py
python merge_data_with_hugging_face.py
python plot_data.py
```

## References
- **Tenwise API:** Tenwise Service. (2025). [Tenwise API](https://apimlqv2.tenwiseservice.nl/html/)
- **PubMed:** National Library of Medicine. [PubMed](https://pubmed.ncbi.nlm.nih.gov/)


