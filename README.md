# Discovering natural-compounds-for paint preservations through Pubmed Mining
## Project Overview
The increasing demand for environmentally sustainable solutions has highlighted the need for
natural antimicrobial preservatives in waterborne paints. This study presents a systematic
approach to identify potential natural compounds for paint preservation using computational
methods. 
## Installation Instructions
1. **Clone the Repository and Set Up Dependencies**: Follow the below steps  to clone the repository and set up the dependencies.

### 1 Clone the Repository and Set Up Dependencies: 

Follow these steps to set up the project on your system.

#### Clone the repository:
```bash
git clone https://github.com/eshita53/Discovering-natural-compounds-for-paint-preservation-through-pubMed-mining
```
#### Navigate to the project directory:
```bash
cd Discovering-natural-compounds-for-paint-preservation-through-pubMed-mining
```
#### Set up the environment (using Conda):
The next step is to configure your environment. The Conda package manager is used in this tutorial. Please ensure that Conda or Miniconda are properly installed and configured on your system. Run the following command inside the folder to create the environment:
```bash
conda env create -f environment.yml
```
#### Activate the environment::
```bash
conda activate paint
```
Note: Always ensure the environment is activated before executing any script.

### 2 Set Up Configuration: 
   - Edit the **`application.json`** file to specify your dataset path and output directories.
### 3 Make Script Executable: 
   - If not already executable, run the following command to 
```bash
chmod +x run.sh
```
## Files and Directories
### Configuration Files
- **`application.json`**: This key configuration file allows you to customize various aspects of the pipeline:
  - **Input Directory**: Specifies the directory where new data files are placed for processing.
  - **Output Directory**: Defines the directory where processed data and predictions are saved.
  - **Image Directory**: Indicates the directory where visualizations of the sensor data are stored.
  - **Anomaly Detection Algorithm**: The algorithm (e.g., One-Class SVM) that will be used to fit the data.
  - **Sensor Names**: Provides a list of sensor names that should be visualized.
  - **Check Interval**: Sets the time interval (in seconds) for how often the input directory should be checked for new files.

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

## Project Working Process
This project automates a data processing pipeline using a combination of data transformation, machine learning, and visualization components. The sequence diagram below outlines the overall workflow.
![image](https://github.com/user-attachments/assets/31b0f75c-faf8-4062-a6df-be4100cede77)[^1]
[^1]: Sequence Diagram created by Bart Barnard

### Workflow Steps

1. **File Monitoring & Retrieval**:
   - The **scheduler** continuously monitors the **input directory** for new files.
   - When a new file is detected, the scheduler retrieves its contents and deletes the original file to ensure the process runs smoothly without redundancy.

2. **Data Transformation**:
   - The retrieved file contents are sent to the **Data Manager** (via the **`data_server.py`** Flask server).
   - The Data Manager utilizes the **`data_prep.py`** script to apply necessary transformations, such as handling missing values and scaling.
   - The transformed data is then sent back to the scheduler.

3. **Model Prediction**:
   - The scheduler forwards the transformed data to the **Model** component (handled by the **`model_server.py`** Flask server).
   - The pre-trained model, which was initially trained and saved using **`model_train.py`**, makes predictions on the transformed data.
   - These predictions are returned to the scheduler and merged with the original transformed data.

4. **Data Storage & Cleanup**:
   - The combined dataset (transformed data + predictions) is saved to the **output directory**.
   - The scheduler also ensures the input file is deleted from the **input directory** to prevent reprocessing.

5. **Visualization**:
   - The merged data, along with sensor and algorithm names, is sent to the **Plotter** (via the **`plot_server.py`** Flask server).
   - The Plotter uses the **`graph_plot.py`** script to generate a graph highlighting different machine statuses.
   - The resulting graph image is returned to the scheduler and saved in the **image directory**.

6. **Continuous Processing**:
   - The scheduler then resumes monitoring the **input directory** for any new files, repeating the entire process seamlessly.

### Key Components

- **Data Preparation**:
  - The **`data_main.py`** script initializes the dataset preparation process. It utilizes classes from **`data_prep.py`** to load and split the pump sensor dataset into training and testing subsets. The training dataset undergoes initial transformations to ensure the model is equipped to handle new data in production environments. The **`model_train.py`** script is used to train the model and save it for future predictions.

- **Data Manager**:
  - The **`data_server.py`** Flask server employs the preprocessing capabilities of **`data_prep.py`** to transform incoming file content, delivering the transformed data through a RESTful API.

- **Model**:
  - The **`model_server.py`** Flask server serves predictions generated by the pre-trained model. The model is trained using the training dataset and is persistent for future use.

- **Plotter**:
  - The **`plot_server.py`** Flask server creates visualizations based on sensor data using **`graph_plot.py`**. It generates images highlighting the different machine statuses and sends these images back to the scheduler.

- **Scheduler**:
  - The **`scheduler.py`** script automates the data processing pipeline, continuously monitoring for new data and executing tasks defined in **`task.py`** to manage the entire workflow.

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

