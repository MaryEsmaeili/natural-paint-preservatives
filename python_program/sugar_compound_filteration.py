
import pandas as pd

def main():
    
    filter_df= pd.read_csv('filtered.csv')
    
    #loading the suagr list
    sugar_list_df = pd.read_csv('data/sugar_list.csv')
    
    filter_df['sugar_compound'] = filter_df['Compound Name'].isin(sugar_list_df['Sugar_based_Compound_list'])

    # Excluded the sugar compounds
    new_filtered_data = filter_df[filter_df['sugar_compound']==False]
    new_filtered_data = new_filtered_data.drop(columns='sugar_compound') # drop that columns
    
    new_filtered_data.to_csv('data/after_sugar_filtered_data.csv', index=False)


if __name__=="__main__":
    main()
