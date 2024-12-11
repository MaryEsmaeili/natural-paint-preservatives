

import pandas as pd
import json
import re
from rdkit import Chem
import os
import zipfile

def check_smiles(smiles):
    mol = Chem.MolFromSmiles(smiles)
    try:
        if mol:
            return True
        else:
            return False
    except:
        return False
    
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
            raise ValueError(f"Expected exactly one CSV file in the ZIP, found: {csv_files}")

        # Extract the valid CSV file
        extracted_path = zip_ref.extract(csv_files[0], output_dir)
        return os.path.abspath(extracted_path)


if __name__ == "__main__":
    app_json = get_json('application.json')
    file_name = app_json['compound_with_properties']
    df = pd.read_csv('chem.csv', delimiter=',')
    df['Molecular Weight'] = pd.to_numeric(df['Molecular Weight'], errors='coerce')
    
    comp_csv= pd.read_csv('/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/python_program/compounds_with_properties/compound_properties.csv', sep= ',')
    print(comp_csv.shape)
    merged_df = pd.read_csv('data/merged_data2.csv', sep= ',')
    print(merged_df.shape)
    comon_name = comp_csv['Compound Name'].isin(merged_df['Compound Name'].tolist())
    print(len(comon_name))
    convo = pd.merge(merged_df, comp_csv, left_on = 'Compound Name', right_on='Compound Name', how='inner')
    print(len(convo['Compound Name'].unique()))
    convo = convo.drop_duplicates(subset=['Compound Name'], keep='first')
    # Check overlapping keys
    overlap = set(merged_df['Compound Name']).intersection(set(comp_csv['Compound Name']))
    print(len(overlap))  # Number of overlapping keys

    # df['Valid']= df['Canonical SMILES'].apply(check_smiles)
    # print(df['Valid'].unique())
    
    
    
    # eu_biocide = app_json['eu_biocide']
    
    # df = pd.read_csv('data/compound_list.csv', sep ="\t")
    # print(df.shape)
    
    # unique_df = df.drop_duplicates(subset= 'CompoundID').reset_index(drop=True)
    # print(unique_df)
    # print(unique_df.shape)
    # unique_df.to_csv('data/last_compound_list.csv', index=False)
    
    
    
    df = pd.read_csv(extract_single_csv_from_zip('/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/python_program/coconut/coconut_complete-10-2024.csv.zip', '/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/python_program/coconut'))
    print(df.shape)
    print(df)
    
    
    
    
    
    # unique_df_copy = unique_df
    # biocide_df = pd.read_excel(eu_biocide, skiprows=1)
    # # print(biocide_df)
    # # print(biocide_df.columns)
    
    # biocide_name_list = set()
    # for compound_name in unique_df['Subject Name']:
    #     for value in biocide_df['Active Substance Name']:
    #         if re.search(re.escape(compound_name), value):
    #             biocide_name_list.add(compound_name)

            
    # print(biocide_name_list)
    # print(len(biocide_name_list))
    
    # # removing biocides from the list
    
    # df = unique_df[~unique_df['Subject Name'].isin(biocide_name_list)]
    
    # df.to_csv('data/new_list.csv',index = False)
    
        
    
    
    
    
    
    
    
   