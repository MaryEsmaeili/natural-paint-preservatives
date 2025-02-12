import pandas as pd
from transformers import AutoTokenizer, AutoModelForMaskedLM
import torch
from rdkit import Chem
import json 
import os
import zipfile
def get_json(file_name):
    """Load JSON data from a file."""
    with open(file_name) as file:
        file_data = json.load(file)
    return file_data

def extract_single_csv_from_zip(zip_path: str, output_dir: str) -> str:

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        # Filter out hidden/system files and select only CSV files
        csv_files = [
            f for f in zip_ref.namelist()
            if f.endswith('.csv') and not f.startswith('__MACOSX/')
        ]

        if len(csv_files) != 1:
            raise ValueError(
                f"Expected exactly one CSV file in the ZIP, found: {csv_files}")

        # Extract the valid CSV file
        extracted_path = zip_ref.extract(csv_files[0], output_dir)
        return os.path.abspath(extracted_path)

# Load the dataset
app_json = get_json('application.json')
input_file = pd.read_csv(app_json('sugar_compound_filteration'))
coconut_file = extract_single_csv_from_zip(app_json['coconut_database_file'], app_json['coconut_database_output_file'])

output_file =  app_json['natural_compound_output_file']

# Load datasets
df = pd.read_csv(input_file)
coconut_df = pd.read_csv(coconut_file)

# Ensure required columns exist
if "Canonical SMILES" not in df.columns:
    raise ValueError("The 'Canonical SMILES' column is missing from the dataset.")

if "clean_smiles" not in coconut_df.columns:
    raise ValueError("The 'clean_smiles' column is missing in the COCONUT dataset.")

# Load ChemBERTa model and tokenizer
tokenizer = AutoTokenizer.from_pretrained("seyonec/ChemBERTa-zinc-base-v1")
model = AutoModelForMaskedLM.from_pretrained("seyonec/ChemBERTa-zinc-base-v1")

# Standardize SMILES strings using RDKit
def standardize_smiles(smiles):
    try:
        mol = Chem.MolFromSmiles(smiles)
        if mol:
            return Chem.MolToSmiles(mol, canonical=True)
    except:
        return None
    return None

# Standardize SMILES in both datasets
df["Standardized_SMILES"] = df["Canonical SMILES"].apply(standardize_smiles)
coconut_df["Standardized_SMILES"] = coconut_df["clean_smiles"].apply(standardize_smiles)

# Drop rows with invalid SMILES
df = df.dropna(subset=["Standardized_SMILES"])
coconut_df = coconut_df.dropna(subset=["Standardized_SMILES"])

# Create a set of SMILES from the COCONUT dataset
coconut_smiles_set = set(coconut_df["Standardized_SMILES"])

# Check if a compound is in the COCONUT dataset
def is_in_coconut(smiles):
    return smiles in coconut_smiles_set

# Use ChemBERTa to predict if a compound is natural
def is_natural_with_chemberta(smiles):
    try:
        inputs = tokenizer(smiles, return_tensors="pt")
        outputs = model(**inputs)
        token_probs = torch.softmax(outputs.logits, dim=-1)
        avg_prob = token_probs.mean().item()
        return avg_prob > 0.7  # Adjust threshold based on validation
    except Exception as e:
        print(f"Error processing SMILES: {smiles} - {e}")
        return False

# Combine both methods to identify natural compounds
def is_natural(smiles):
    in_coconut = is_in_coconut(smiles)
    chemberta_prediction = is_natural_with_chemberta(smiles)
    # Use OR logic: a compound is natural if either method identifies it as natural
    return in_coconut or chemberta_prediction

# Apply the function to the dataset
df["Is_Natural"] = df["Standardized_SMILES"].apply(is_natural)

# Filter natural compounds
natural_compounds = df[df["Is_Natural"]]

# Save natural compounds to a new CSV file
natural_compounds.to_csv(output_file, index=False)

print(f"Natural compounds identified and saved to {output_file}.")