import pandas as pd
import json
import re

def get_json(file_name):
    """Load JSON data from a file."""
    with open(file_name) as file:
        file_data = json.load(file)
    return file_data

def main():
    app_json = get_json('application.json')
    new_filtered_data = pd.read_csv(app_json['pmid_clf'])
    hazzard_file_path = app_json['hazzardous_chem']
    hazzard_file = get_json('/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/src/california/PubChemAnnotations_California Office of Environmental Health Hazard Assessment (OEHHA)_heading=Record Description.json') 
    names = [entry["Name"].casefold() for entry in hazzard_file["Annotations"]["Annotation"]]  # case-insensitive matching
    new_filtered_data['hazzard_chem'] = new_filtered_data['Compound Name'].isin(names)
    new_filtered_data = new_filtered_data[new_filtered_data['hazzard_chem'] == False]
    new_filtered_data= new_filtered_data.drop(columns='hazzard_chem')
    new_filtered_data.to_csv(app_json['hazzardous_filtereation'], index = False)
    
if __name__=="__main__":
    main()
