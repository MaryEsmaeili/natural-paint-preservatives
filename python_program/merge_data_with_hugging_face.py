"""
This script merge the natural compounds file with other attribute of the copounds to get a
merged dataset.

"""
import pandas as pd
import re
import json
def get_json(file_name):
    """Load JSON data from a file."""
    with open(file_name) as file:
        file_data = json.load(file)
    return file_data

def main():
    app_json = get_json('application.json')
    filtered_data = pd.read_csv(app_json['functional_group'])
    hugging_face_np = pd.read_csv(app_json['natural_compound_output_file'])
    columns_to_drop = [x for x in hugging_face_np.columns if re.match(r'Unnamed:.*', x)]
    if len(columns_to_drop) >0:
        hugging_face_np = hugging_face_np.drop(columns=columns_to_drop)
    print(hugging_face_np)
    columns_to_drop = [x for x in filtered_data.columns if re.match(r'Unnamed:.*', x)]
    if len(columns_to_drop) >0:
        filtered_data = filtered_data.drop(columns=columns_to_drop)
    filtered_data['validate'] =filtered_data['Compound Name'].isin(hugging_face_np['Compound Name'])
    filtered_data = filtered_data[filtered_data['validate'] == True]
    pmid_cf = pd.read_csv(app_json['pmid_clf'])
    print(pmid_cf.columns)
    pmid_cf['validate'] = pmid_cf['Compound Name'].isin(filtered_data['Compound Name'])
    df = pmid_cf[pmid_cf['validate'] ==True]
    df.reset_index(drop=True, inplace=True)
    filtered_data.reset_index(drop=True, inplace=True)
    filtered_data[['Microbiome_pmids', 'Classification_score']] = df[['Microbiome_pmids', 'Classification_score']]
    cols = ['sugar_compound', 'hazzard_chem', 'antifungual_validate', 'validate']
    for col in cols:
        if col in filtered_data.columns:
            filtered_data = filtered_data.drop(columns=col)
    filtered_data.to_csv(app_json['merged_dataset'], index=False)
if __name__ == '__main__':
    main()