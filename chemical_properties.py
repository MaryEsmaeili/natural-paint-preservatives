import pandas as pd
import pubchempy as pcp
import ssl
from tqdm import tqdm

# Bypass SSL verification for testing
ssl._create_default_https_context = ssl._create_unverified_context

# Load the CSV file with the list of natural compounds
file_path = 'natural_compounds.csv'
compounds_df = pd.read_csv(file_path)

# Step 1: Function to retrieve multiple properties from PubChem
def get_compound_properties(compound_name):
    try:
        compound = pcp.get_compounds(compound_name, 'name')
        if compound:
            # Extract desired properties
            mol_weight = compound[0].molecular_weight
            logp = compound[0].xlogp if compound[0].xlogp else 'N/A'  # logP for solubility
            boiling_point = compound[0].boiling_point if 'boiling_point' in compound[0].to_dict() else 'N/A'
            
            return mol_weight, logp, boiling_point
        else:
            return None, None, None
    except Exception as e:
        return None, None, None

# Step 2: Create new columns and fetch properties for each compound
compounds_df['Molecular Weight'] = None
compounds_df['logP (Solubility)'] = None
compounds_df['Boiling Point'] = None

for idx, compound in tqdm(compounds_df.iterrows(), total=len(compounds_df), desc="Fetching Properties"):
    compound_name = compound['Compound Name']
    mol_weight, logp, boiling_point = get_compound_properties(compound_name)
    
    compounds_df.at[idx, 'Molecular Weight'] = mol_weight
    compounds_df.at[idx, 'logP (Solubility)'] = logp
    compounds_df.at[idx, 'Boiling Point'] = boiling_point

# Save the enriched data into a new CSV file
compounds_df.to_csv('natural_compounds_with_properties.csv', index=False)

print(compounds_df.head())  # Display the first few rows to verify
