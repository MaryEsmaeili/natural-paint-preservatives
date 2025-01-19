import pandas as pd


def main():
    new_filtered_data = pd.read_csv('last_filteration/after_hazzard_chem_filteration.csv')
    print(new_filtered_data.shape)
    # antifungal_agent_datasets
    
    antifungal_df = pd.read_excel('/Users/eshita-pc/Documents/finding_natural_preservation_for_paint/python_program/Antifungal_agent_and_medicine_datasets/Antifungal_agent_and_known_medicine.xlsx')
    
    antifungal_df = antifungal_df[~antifungal_df['Compound Name'].isnull()]  
    antifungal_df = antifungal_df[antifungal_df['Reason(Source pubchem)'].str.strip() != '']
    antifungal_df['Compound Name']= antifungal_df['Compound Name'].str.casefold()
    new_filtered_data['antifungual_validate'] = new_filtered_data['Compound Name'].isin(antifungal_df['Compound Name'])
    print(new_filtered_data[new_filtered_data['antifungual_validate']==False].to_csv('last_filteration/after_antifungal_agent_filteration.csv', index=False))
    
if __name__=="__main__":
    main()
