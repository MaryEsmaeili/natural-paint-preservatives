
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

def main():
    
    filter_df= pd.read_csv('filtered.csv')
    ## finding_article_microbiome:
    #loading the suagr list
    sugar_list_df = pd.read_csv('last_filteration/sugar_list.csv')

    with_pmid_clf_score = pd.read_csv('pmid_clf.csv')
    
    df_all_microbe_pmids = with_pmid_clf_score[with_pmid_clf_score['Microbiome_pmids'].apply(lambda x: isinstance(x, list) and len(x) > 0 if isinstance(x, list) else (x != '[]' and bool(x)))]
    
    filter_df['sugar_compound'] = filter_df['Compound Name'].isin(sugar_list_df['Sugar_based_Compound_list'])

    # Excluded the sugar compounds
    new_filtered_data = filter_df[filter_df['sugar_compound']==False]
    print(new_filtered_data['Compound Name'].tolist())
    new_filtered_data.to_csv('last_filteration/new-filtered_data.csv')
    print(new_filtered_data)

    scaler = MinMaxScaler()
    new_filtered_data['scaled_bacteria_local_mi'] = scaler.fit_transform(new_filtered_data[''])

if __name__=="__main__":
    main()
