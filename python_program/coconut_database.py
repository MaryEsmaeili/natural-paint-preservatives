import requests
import pandas as pd
from multiprocessing import Pool
import time
import json
import os
import zipfile
import re


class CoconutDBAPI:

    def __init__(self, base_url, email, password) -> None:
        self.base_url = base_url
        self.headers = self.get_headers(email, password)

    def _get_access_token(self, email, password):

        payload = {
            "email": email,
            "password": password
        }
        response = requests.post(
            f"{self.base_url}/api/auth/login", json=payload)
        if response.status_code == 200:
            result = response.json()
            return result

    def get_headers(self, email, password):
        access = self._get_access_token(email, password)
        headers = {
            "Authorization": f"{access['token_type']} {access['access_token']}",
            "Content-Type": "application/json"
        }
        return headers

    def get_smiles(self, smile):
        """Search for a molecule by its canonical SMILES representation."""
        payload = {
            "search": {
                "scopes": [],
                "filters": [{
                    "field": "canonical_smiles",
                    "operator": "=",
                    "value": smile
                }],
                "selects": [
                    {"field": "identifier"},
                    {"field": "name"},
                    {"field": "canonical_smiles"}
                ]
            }
        }
        try:
            response = requests.post(
                f"{self.base_url}/api/molecules/search/",
                json=payload,
                headers=self.headers
            )
            response.raise_for_status()
            data = response.json()
            return data.get('data', [])
        except requests.exceptions.RequestException as e:
            print(f"Error in fetching smiles: {e}")
            return []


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


if __name__ == "__main__":

    app_json = get_json('application.json')
    input_file = app_json['coconut_database_file']
    output_file = app_json['coconut_database_output_file']
    df_path = app_json['pmid_clf']
    coconut_df = pd.read_csv(
        extract_single_csv_from_zip(input_file, output_file))
    
    print(coconut_df.shape)
    print(coconut_df.columns)

    df = pd.read_csv(
        app_json['sugar_compound_filteration'])
    
    coconut_valid = df
    coconut_valid['canonical_smile_valid'] = df['Canonical SMILES'].isin(
        coconut_df['canonical_smiles'])

    coconut_valid['cas_valid'] = df['CAS Number'].isin(coconut_df['cas'])
    coconut_valid['name_valid'] = df['Compound Name'].isin(coconut_df['name'])


    both_true = coconut_valid[(coconut_valid['canonical_smile_valid'] == True) & (
        coconut_valid['cas_valid'] == True)]
    
    print('Both smile and cas are true')
    print(both_true)

    true_smile = coconut_valid[coconut_valid['canonical_smile_valid'] == True]
    true_smile.to_csv('data/smile.csv', index=False)

    true_cas = coconut_valid[coconut_valid['cas_valid'] == True]
    true_cas.to_csv('data/cas.csv', index=False)

    true_name = coconut_valid[coconut_valid['name_valid'] == True]
    true_name.to_csv('data/name.csv', index=False)

   