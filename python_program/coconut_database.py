import requests
import pandas as pd
from multiprocessing import Pool
import  time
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
            # access_token = result['access_token']
            # token_type = result['token_type']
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
            raise ValueError(f"Expected exactly one CSV file in the ZIP, found: {csv_files}")

        # Extract the valid CSV file
        extracted_path = zip_ref.extract(csv_files[0], output_dir)
        return os.path.abspath(extracted_path)


if __name__ == "__main__":
    
    # url = 'https://coconut.naturalproducts.net/'
    # email = ""
    # password = ""
    # db = CoconutDBAPI(url, email, password)

    # # smile_list = "CC(C)C(=O)O"
    # def get_smiles(smiles_list):
    #     for i in smiles_list:
    #         yield i
    coconut_df = pd.read_csv(extract_single_csv_from_zip('/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/python_program/coconut/coconut_complete-10-2024.csv.zip', '/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/python_program/coconut'))
    print(coconut_df.shape)
    print(coconut_df.columns)
    
    df = pd.read_csv('/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/python_program/last_filteration/after_antifungal_agent_filteration.csv', delimiter=',')
    # # args_smile= next(get_smiles(df['Canonical SMILES']))
    print(df.shape)
    coconut_valid = df
    coconut_valid['canonical_smile_valid'] = df['Canonical SMILES'].isin(coconut_df['canonical_smiles'])
    
    coconut_valid['cas_valid']  = df['CAS Number'].isin(coconut_df['cas'])
    coconut_valid['name_valid'] = df['Compound Name'].isin(coconut_df['name'])
    # print(cannonical_smile)
    # print(len(cannonical_smile[cannonical_smile == True]) )
    
    both_true = coconut_valid[(coconut_valid['canonical_smile_valid'] == True) & (coconut_valid['cas_valid'] == True)]
    print('Both smile and cas are true')
    print(both_true)
    
    true_smile = coconut_valid[coconut_valid['canonical_smile_valid'] == True]
    true_smile.to_csv('last_try/smile.csv',index=False)
    
    
    true_cas = coconut_valid[coconut_valid['cas_valid'] == True]
    true_cas.to_csv('last_try/cas.csv', index=False)
    
    true_name = coconut_valid[coconut_valid['name_valid'] == True]
    true_name.to_csv('last_try/name.csv',index=False)
        
    ####checking with hugging face natural compound 
    hugging_face_np = pd.read_csv('/Users/eshita-pc/Downloads/natural_compounds (1).csv')
    columns_to_drop = [x for x in hugging_face_np.columns if re.match(r'Unnamed:.*', x)]
    hugging_face_np = hugging_face_np.drop(columns=columns_to_drop)
    print(hugging_face_np)
    
    check_df = df
    hugging_face_np['natural_compound_validation_cas']  = hugging_face_np['Compound Name'].isin(true_cas['Compound Name'])
    hugging_face_np['natural_compound_validation_name']  = hugging_face_np['Compound Name'].isin(true_name['Compound Name'])

    print(hugging_face_np[hugging_face_np['natural_compound_validation_cas']==True])
    print(hugging_face_np[hugging_face_np['natural_compound_validation_name']==True])
   
    
    # print(true_smile[true_smile['CAS Number'].isin(coconut_df['cas'])])
    # print((len(true_smile['CAS Number'])))
    # print(coconut_valid[coconut_valid['name_valid'] == True])
    
    # three_true = coconut_valid[(coconut_valid['canonical_smile_valid'] == True) & (coconut_valid['cas_valid'] == True) & (coconut_valid['name_valid']==True)]
    # print(three_true)
    
    # start_time = time.time()
    # print(start_time)
    # with Pool(5) as p:
    #     results = p.map(db.get_smiles, df['Canonical SMILES'].tolist())
    # # flatten the results
    # # print(type(results))
    # results = [res for res in results if res is not None]
    # result = [item for sublist in results for item in sublist]
    # print(f"End_time: {time.time()-start_time}")
    # # print(result)
    # # print(len(result))
    # with open('result.json','w') as file:
    #     json.dump(result,file)
    
    # app_json = get_json('result.json')
    
    # cal = []
    # for i in app_json:
    #     print(i['canonical_smiles'])
    #     cal.append(i['canonical_smiles'])        
    # print(cal)
    # j=0
    # for i in df['Canonical SMILES'].tolist():
    #     if i in cal:
    #         j+=1
    
    # print(j)
            
    
    # print(app_json['canonical_smiles'])
