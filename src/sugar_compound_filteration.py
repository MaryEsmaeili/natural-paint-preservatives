
import pandas as pd
import json
def get_json(file_name):
    """Load JSON data from a file."""
    with open(file_name) as file:
        file_data = json.load(file)
    return file_data

def main():
    app_json = get_json('application.json')
    filtered_df= pd.read_csv(app_json('antifungal_filteration'))
    
    #loading the suagr list
    sugar_list_df = pd.read_csv(app_json('scraped_sugar_list'))
    
    filtered_df['sugar_compound'] = filtered_df['Compound Name'].isin(sugar_list_df['Sugar_based_Compound_list'])

    # Excluded the sugar compounds
    new_filtered_data = filtered_df[filtered_df['sugar_compound']==False]
    new_filtered_data = new_filtered_data.drop(columns='sugar_compound') # drop that columns
    
    new_filtered_data.to_csv(app_json['sugar_compound_filteration'], index=False)


if __name__=="__main__":
    main()
