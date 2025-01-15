from api_call_functions import *
import json
from multiprocessing import Pool
import re
import pandas as pd

def get_json(file_name):
    """Load JSON data from a file."""
    with open(file_name) as file:
        file_data = json.load(file)
    return file_data

def chunk_data(data, chunk_size):
    """Split data into chunks of specified size."""
    for i in range(0, len(data), chunk_size):
        yield data[i:i + chunk_size]


def process_keyword_pmid(args):
    """Process each keyword to retrieve corresponding PMIDs."""
    word, session, url, api_key, ret_max = args
    return get_refset_free_search_pmids(session, url, api_key, ret_max, word)


def process_pmid_concept(args):
    """Retrieve concepts associated with a list of PMIDs."""
    pmids, session, url, api_key, ret_max = args
    return get_refset_concepts(session, url, api_key, ret_max, pmids)


def process_concepset_relation_vocabs(args):
    """Fetch concept set relations for given vocabularies."""
    concepsets, session, url, api_key, ret_max, vocab_id = args
    return get_api_concepsets_relations(session, url, api_key, ret_max, concepsets, vocab_ids=vocab_id)


def process_concepset_relation_bacteria(args):
    """Fetch relations between concept sets and bacteria."""
    concepsets, session, url, api_key, ret_max, target_list = args
    
    return get_api_concepsets_relations(session, url, api_key, ret_max, concepsets, target_list=target_list)


def process_annotation(args):
    """Retrieve annotations for a list of IDs."""
    ids, session, url, payload, ret_max = args
    return get_annotation(session, url, payload, ret_max, ids)

def process_relation_evidence(args):
    """Retrieve evidence for the  a subject id and objects id."""
    subject_id, object_id, session, url, api_key, ret_max, ordering = args
    return get_api_relation_evidence(session, url, api_key, ret_max, subject_id, object_id, ordering)

def process_article_classifications(args):
    """Retrieve evidence for the  a subject id and objects id."""
    pmids, session, url, payload, ret_max = args
    return get_article_score(session, url, payload, ret_max, pmids)

def get_smiles(smiles_list):
    for i in smiles_list:
        yield i


def process_rows(row, chunk_size, session, url, payload, ret_max):
    
    pmid_list = row['pmid_list']
    
    chunks_pmids = list(
        chunk_data(pmid_list, chunk_size))
    args_article_clf = [
        (chunk, session, url, payload, ret_max) for chunk in chunks_pmids
    ]
    with Pool(5) as pool:
        results = pool.map(process_article_classifications, args_article_clf)

    com_result = [ res for sublist in results for res in sublist]
    micro_pmid = []
    classifier_score = []
    
    for result in com_result:
        print(result['classifier'])
        
        if re.match(r"^microbiome_\w+\b", result['classifier'], re.IGNORECASE):
            micro_pmid.append(result['abs_id'])
            classifier_score.append(result['classifier_score'])
    return micro_pmid, classifier_score

def get_pmid_classifications(df, chunk_size, session, url, payload, ret_max ):
    
    df[['Microbiome_pmids', 'Classification_score']] = df.apply(lambda row: pd.Series(process_rows(row, chunk_size, session, url, payload, ret_max)), axis=1)
    
    return df
            

            
        
         
    

    


