import pandas as pd
import json

def get_json(file_name):
    """Load JSON data from a file."""
    with open(file_name) as file:
        file_data = json.load(file)
    return file_data

def main():
    app_json = get_json('application.json')
    filtered_data= pd.read_csv(app_json('hazzardous_filtereation'))
    # antifungal_agent_datasets
    antifungal_df = pd.read_excel(app_json['antifungal_agent'])
    antifungal_df = antifungal_df[~antifungal_df['Compound Name'].isnull()]  
    antifungal_df = antifungal_df[antifungal_df['Reason(Source pubchem)'].str.strip() != '']
    antifungal_df['Compound Name']= antifungal_df['Compound Name'].str.casefold()
    filtered_data['antifungual_validate'] = filtered_data['Compound Name'].isin(antifungal_df['Compound Name'])
    df = filtered_data[filtered_data['antifungual_validate']==False]
    df = df.drop(columns='antifungual_validate')
    df.to_csv('data/after_antifungal_agent_filteration.csv', index=False)
    filtered_data[filtered_data['antifungual_validate']==False].to_csv('data/after_antifungal_agent_filteration.csv', index=False)
    
if __name__=="__main__":
    main()
