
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
    app_json = get_json('application.json')
    compound_properties_file = app_json['compound_with_chem_properties']
    compound_file = app_json['output_file']
    chem_properties_df = pd.read_csv(compound_properties_file, delimiter=',')
    merged_df = pd.read_csv(compound_file)
    eu_biocide = app_json['eu_biocide']
    nl_biocide = app_json['nl_biocide']
    api_key = app_json['api_key']
    url = app_json['base_url']
    refer_url = app_json['refer_url']
    chunk_size = 400

    # Session startedclea
    session, payload = session_start(api_key, url, refer_url)

    # Setting the maximum results to a large number so that every result is gathered
    ret_max = 1000000000

    chem_properties_df = pd.merge(merged_df, chem_properties_df,
                                  left_on='Compound Name', right_on='Compound Name', how='inner')
    chem_properties_df = chem_properties_df.drop_duplicates(
        subset=['Compound Name'], keep='first')

    # molecular weight >150 and <1000 filterations
    chem_properties_df['Molecular Weight'] = pd.to_numeric(
        chem_properties_df['Molecular Weight'], errors='coerce')
    chem_properties_df = chem_properties_df[(chem_properties_df['Molecular Weight'] > 150.0) & (
        chem_properties_df['Molecular Weight'] <= 1000.0)]

    # biocide_filterations:
    filter_biocide = BiocidesFilterations(
        chem_properties_df, eu_biocide, nl_biocide)
    filter_biocide.df.to_csv(
        'data/after_biocide_weight_filteration.csv', index=False)
   # finding_article_microbiome:
    with_pmid_clf_score = get_pmid_classifications(
        filter_biocide.df, chunk_size, session, url, payload, ret_max)
    with_pmid_clf_score.to_csv('data/pmid_clf.csv', index=False)


if __name__ == "__main__":
    main()
