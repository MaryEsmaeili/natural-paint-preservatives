"""
This script  w

"""
import pandas as pd
import re
def main():
    filtered_data = pd.read_csv('data/with_functional_groups.csv')
    hugging_face_np = pd.read_csv('/Users/eshita-pc/Downloads/natural_compounds (1).csv')
    columns_to_drop = [x for x in hugging_face_np.columns if re.match(r'Unnamed:.*', x)]
    hugging_face_np = hugging_face_np.drop(columns=columns_to_drop)
    print(hugging_face_np)
    columns_to_drop = [x for x in filtered_data.columns if re.match(r'Unnamed:.*', x)]
    filtered_data = filtered_data.drop(columns=columns_to_drop)
    filtered_data['validate'] =filtered_data['Compound Name'].isin(hugging_face_np['Compound Name'])
    filtered_data = filtered_data[filtered_data['validate'] == True]
    print(filtered_data)
    
    pmid_cf = pd.read_csv('/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/python_program/last_try/pmid_clf.csv', sep=',')
    print(pmid_cf.columns)
    pmid_cf['validate'] = pmid_cf['Compound Name'].isin(filtered_data['Compound Name'])
    df = pmid_cf[pmid_cf['validate'] ==True]
    df.reset_index(drop=True, inplace=True)
    filtered_data.reset_index(drop=True, inplace=True)
    filtered_data[['Microbiome_pmids', 'Classification_score']] = df[['Microbiome_pmids', 'Classification_score']]
   
    filtered_data.drop(columns=['sugar_compound', 'hazzard_chem', 'antifungual_validate', 'validate'], inplace=True)
    filtered_data.to_csv('/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/python_program/final_dataset/final_dataset.csv', index=False)
if __name__ == '__main__':
    main()