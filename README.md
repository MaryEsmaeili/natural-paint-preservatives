# Discovering natural-compounds-for paint preservations through Pubmed Mining
## Project Overview
The increasing demand for environmentally sustainable solutions has highlighted the need for
natural antimicrobial preservatives in waterborne paints. This study presents a systematic
approach to identify potential natural compounds for paint preservation using computational
methods. 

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
  
### Python Scripts
- **`data_prep.py`**: Contains classes for loading, splitting, and preprocessing the dataset.
- **`data_main.py`**: Loads the dataset, splits it, and trains the machine learning model.
- **`model_train.py`**: Contains the class responsible for training the model and saving it for future predictions.
- **`model_server.py`**: A Flask server that serves pre-trained anomaly detection model predictions.
- **`data_server.py`**: A Flask server serving preprocessed, transformed, and scaled data through a RESTful API.
- **`graph_plot.py`**: Contains functions for creating graphs of sensor data and filtering data based on machine status.
- **`plot_server.py`**: A Flask server that serves graph images of the required sensor names through a RESTful API.
- **`scheduler.py`**: Automates the data processing pipeline with scheduled tasks, including API calls for data transformations, predictions, and visualizations.
- **`task.py`**: Contains helper functions and task lists that the scheduler uses.

### Scripts
- **`script.sh`**: A bash script to run the entire application. Ensure it’s executable before running.


## Installation Instructions
### 1. Clone the Repository and Set Up Dependencies: 
Follow the below steps  to clone the repository and set up the dependencies.

#### Clone the repository:
Using the following command clone the repository.
```bash
git clone https://github.com/eshita53/Discovering-natural-compounds-for-paint-preservation-through-pubMed-mining
```
#### Navigate to the project directory:
Then go to the folder that contains the repository contents.
```bash
cd Discovering-natural-compounds-for-paint-preservation-through-pubMed-mining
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

This project extracts compounds from **PubMed** using the **Tenwise API**, applies filtration to narrow down the list, uses **ChemBERTa** to identify natural compounds, and applies various clustering algorithms to group compounds based on similarities. Finally, specific criteria are applied to select compounds that are both natural and possess antimicrobial properties.  

The diagram below outlines the overall workflow:  

![Workflow Diagram](https://github.com/eshita53/Discovering-natural-compounds-for-paint-preservation-through-pubMed-mining/blob/main/src/workflow_diagram/workflow_diagram.png)





## Running the Application

### Automatic Execution
Run the following command to start the application: `./script.sh`

### Manual Execution
1. First, execute the `python data_main.py` script to load the dataset, split it, train the model, and save it for future use.
2. Execute the `python data_server.py`, `python model_server.py`, and `python plot_server.py` scripts to run the Data Manager, Model, and Plotter servers in the background.
3. Run the `python scheduler.py` script to start the entire working process.

### Testing the Application
- **Test Files**: Use the two split datasets (July and August) to test the application. Place one of these files in the **input directory** to test the system.
- **Expected Outputs**: Processed data files will appear in the **output directory**, and corresponding images will be saved in the **image directory**.

## References
- **Tenwise API:** Tenwise Service. (2025). [Tenwise API](https://apimlqv2.tenwiseservice.nl/html/)
- **PubMed:** National Library of Medicine. [PubMed](https://pubmed.ncbi.nlm.nih.gov/)


