
from required_functions import *
from data_formatting import *
import json
from session import *
import pandas as pd
from multiprocessing import Pool
from coconut_database import CoconutDBAPI
from biocide_filterations import BiocidesFilterations
import time

def main():
    chem_properties_df = pd.read_csv(compound_with_properties, delimiter=',')

    chem_properties_df = pd.merge(merged_df, chem_properties_df, left_on = 'Compound Name', right_on='Compound Name', how='inner')
    chem_properties_df = chem_properties_df.drop_duplicates(subset=['Compound Name'], keep='first')

    
    # chem_properties_df.to_csv('chem.csv')
    #new try
    chem_properties_df.to_csv('last_try/chem.csv')

    # molecular weight >150 and <1000 filterations 
    chem_properties_df['Molecular Weight'] = pd.to_numeric(chem_properties_df['Molecular Weight'], errors='coerce')
    chem_properties_df = chem_properties_df[(chem_properties_df['Molecular Weight']> 150.0) & (chem_properties_df['Molecular Weight'] <=1000.0)]
    
    # biocide_filterations:
    filter_biocide = BiocidesFilterations(chem_properties_df,eu_biocide,nl_biocide)
    
    #new_try
    filter_biocide.df.to_csv('last_try/filtered.csv')
    # print(filter_biocide.df.to_csv('filtered.csv'))

    
    
    ## finding_article_microbiome:
    
    with_pmid_clf_score = get_pmid_classifications(filter_biocide.df, chunk_size, session, url, payload, ret_max )
    
    # with_pmid_clf_score.to_csv('pmid_clf.csv')
    with_pmid_clf_score.to_csv('last_try/pmid_clf.csv')

    
    print(with_pmid_clf_score.shape)
    
if __name__ == "__main__":
    main()