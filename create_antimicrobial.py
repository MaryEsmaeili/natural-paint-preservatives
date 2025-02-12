import pandas as pd

# Define the list of antimicrobial compounds grouped by their categories
antimicrobial_compounds = {
    "Aminoglycosides": ["Amikacin"],
    "Aminonucleosides": ["Puromycin"],
    "Anthracyclines": ["Doxorubicin", "Daunorubicin"],
    "Beta-lactamase inhibitors": ["Clavulanic Acid", "Sulbactam", "Avibactam", "Tazobactam", "BAL29880"],
    "Carbapenems": ["Faropenem", "Imipenem", "Panipenem", "Biapenem", "Meropenem", "Meropenem_compound2", "Doripenem", "Ertapenem"],
    "Cephalosporins": ["Cefoxitin", "Cefotaxime", "Cefepime", "Nitrocefin", "Cefpirome", "Ceftobiprole", "Ceftazidime"],
    "Efflux pumps inhibitors": ["Amitriptyline", "Chlorpromazine", "NMP (1-(Naphthalen-1-ylmethyl)piperazine)", "MBX2319"],
    "Fusidanes": ["Fusidic Acid"],
    "Monocyclic beta-lactams": ["Aztreonam", "Tigemonam", "Carumonam", "BAL19764", "Nocardicin", "BAL30072"],
    "Oxazolidinones": ["Linezolid", "Sutezolid"],
    "Tetracyclines": ["Minocycline", "Tigecycline"],
    "Penicillins": ["Aminopenicillanic Acid", "Benzylpenicillin", "Ampicillin", "Amoxicillin", 
                    "Carbenicillin", "Ticarcillin", "Oxacillin", "Azlocillin", "Dicloxacillin", "Piperacillin"],
    "Quinolones": ["Nalidixic Acid", "Norfloxacin", "Enoxacin", "Ciprofloxacin", "Enrofloxacin", 
                   "Levofloxacin", "Fleroxacin"]
}

# Convert the dictionary into a DataFrame
data = []
for category, compounds in antimicrobial_compounds.items():
    for compound in compounds:
        data.append({"Category": category, "Compound": compound})

df = pd.DataFrame(data)

# Save the DataFrame to a CSV file
output_file = "data/antimicrobial_compounds.csv"
df.to_csv(output_file, index=False)

output_file


import pandas as pd
from rdkit import Chem
from rdkit.Chem import MolToSmiles
import requests

# Load the antimicrobial compounds CSV file
input_file = "data/antimicrobial_compounds.csv"
df = pd.read_csv(input_file)

# Function to fetch SMILES from PubChem using compound name
def fetch_smiles_from_pubchem(compound_name):
    try:
        url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{compound_name}/property/CanonicalSMILES/JSON"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            smiles = data["PropertyTable"]["Properties"][0]["CanonicalSMILES"]
            return smiles
    except Exception as e:
        print(f"Error fetching SMILES for {compound_name}: {e}")
    return None

# Function to standardize SMILES using RDKit
def standardize_smiles(smiles):
    try:
        mol = Chem.MolFromSmiles(smiles)
        if mol:
            return Chem.MolToSmiles(mol, canonical=True)
    except:
        return None
    return None

# Add columns for SMILES and standardized SMILES
df["SMILES"] = df["Compound"].apply(fetch_smiles_from_pubchem)
df["Standardized_SMILES"] = df["SMILES"].apply(lambda x: standardize_smiles(x) if pd.notnull(x) else None)

# Save the updated DataFrame with SMILES to a new CSV file
output_file = "data/antimicrobial_compounds_with_smiles.csv"
df.to_csv(output_file, index=False)

print(f"Updated file saved with SMILES as {output_file}")