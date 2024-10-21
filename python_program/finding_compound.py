
"""_summary_
This script is used to find the initials compound list.
"""

from api_call_functions import *
from output_write import *
import json
from session import *
import pandas as pd
from multiprocessing import Pool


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
    """Retrieve evidence for the  a subject id and objects ids."""
    subject_ids, object_ids, session, url, api_key, ret_max = args
    return get_evidence(session, url, api_key, ret_max, subject_ids, object_ids)


if __name__ == '__main__':

    app_json = get_json('application.json')
    api_key = app_json['api_key']
    url = app_json['base_url']
    refer_url = app_json['refer_url']
    interested_list = app_json['interested_bacteria_list']
    added_concept_id = app_json['concept_id']
    new_search_word = app_json['new_search_word']
    vocab_id = app_json['vocab']
    chunk_size = 400
    output_file = app_json['output_file']

    # Session started
    session, payload = session_start(api_key, url, refer_url)

    # Setting the maximum results to a large number so that every result is gathered
    ret_max = 100000000

    # Prepare arguments for keyword search
    args_free_search = [(word, session, url, api_key, ret_max)
                        for word in new_search_word]

    # Process keyword to PMIDs
    with Pool(5) as p:
        results = p.map(process_keyword_pmid, args_free_search)

    # Flatten and removing duplicates results
    keyword_pmid = set([pmid for sublist in results for pmid in sublist])

    # Chunking PMIDs for concepts processing
    chunks_pmid = list(chunk_data(list(keyword_pmid), chunk_size))
    args_pmid_concept = [(chunk, session, url, api_key, ret_max)
                         for chunk in chunks_pmid]

    # Process PMIDs to concepts
    with Pool(5) as p:
        results = p.map(process_pmid_concept, args_pmid_concept)

    concept_ids = set()
    for pmids_2_concepts in results:
        if pmids_2_concepts:
            concept_ids.update(sum(pmids_2_concepts, []))

    concept_ids.update(added_concept_id)

    # Prepare arguments for concept set vocab relations
    chunks_concept_set_vocab_relations = list(
        chunk_data(list(concept_ids), chunk_size))
    args_conceptset_relation_vocabs = [
        (chunk, session, url, api_key, ret_max, vocab_id) for chunk in chunks_concept_set_vocab_relations
    ]

    # Process concept set vocab relations
    with Pool(5) as p:
        results = p.map(process_concepset_relation_vocabs,
                        args_conceptset_relation_vocabs)

    relation_with_vocabs = [item for sublist in results for item in sublist]
    object_ids = set()
    results = sorted(relation_with_vocabs,
                     key=lambda x: x['local_mi'], reverse=True)
    object_ids.update([x['object'] for x in results])

    #Ignore this for now
    # get relation evidence of search_terms concept id and vocabs
    # Prepare arguments for getting relation evidence
    # chunks_subjects_id_relations_evidence = list(
    #     chunk_data(list(concept_ids), chunk_size))
    # chunks_objects_id_relations_evidence = list(
    #     chunk_data(list(object_ids), chunk_size))
    # args_vocabs_relation_evidence = [
    #     (chunk_subject, chunk_object, session, url, api_key, ret_max)
    #     for chunk_subject, chunk_object in zip(chunks_subjects_id_relations_evidence, chunks_objects_id_relations_evidence)
    # ]
    # # Process  the evidence api for search terms and vocabs
    # with Pool(5) as p:
    #     results = p.map(process_relation_evidence,
    #                     args_vocabs_relation_evidence)

    # evidence_search_term_results = [
    #     item for sublist in results for item in sublist]

    # Prepare arguments for concept set relations with interested bacteria
    chunks_concept_set_relations = list(
        chunk_data(list(object_ids), chunk_size))
    args_conceptset_relation = [(chunk, session, url, api_key, ret_max, interested_list)
                                for chunk in chunks_concept_set_relations]

    # Process concept set relations with interested bacteria
    with Pool(5) as p:
        results = p.map(process_concepset_relation_bacteria,
                        args_conceptset_relation)

    relation_with_interested_bac = [
        item for sublist in results for item in sublist]
    second_rel_obj_ids = {x['object']: 1 for x in relation_with_interested_bac}

    #Ignore this for now
    # get relation evidence of for compounds and interested bacteria list
    # Prepare arguments for the relation evidence
    # chunks_subjects_id = list(
    #     chunk_data(list(object_ids), chunk_size))
    # chunks_objects_id = list(
    #     chunk_data(list(interested_list), chunk_size))
    # args_bacteria_relation_evidence = [
    #     (chunk_subject, chunk_object, session, url, api_key, ret_max,)
    #     for chunk_subject, chunk_object in zip(chunks_subjects_id, chunks_objects_id)
    # ]
    # # Process  the evidence api for search terms and vocabs
    # with Pool(5) as p:
    #     results = p.map(process_relation_evidence,
    #                     args_bacteria_relation_evidence)

    # evidence_compound_bacteria_results = [
    #     item for sublist in results for item in sublist]
            

    # Combine object ids (subject id for the bacteria relations) with the bacteria relations object id  for annotations
    ids = list(object_ids) + list(second_rel_obj_ids.keys())
    chunk_data_annot = list(chunk_data(ids, chunk_size))

    args_annotation = [(chunk, session, url, payload, ret_max)
                       for chunk in chunk_data_annot]

    # Process annotations
    with Pool(5) as p:
        results = p.map(process_annotation, args_annotation)

    annotation_results = {}
    for result in results:
        annotation_results.update(result)

    relation_with_interested_bac = sorted(relation_with_interested_bac, key= lambda x: x['local_mi'], reverse=True)
    relation_with_vocabs = sorted(relation_with_vocabs, key= lambda x: x['local_mi'], reverse=True)
    
    with open('data/compound_relatons_with_bacteria.csv','w') as file:
        file.write(str(relation_with_interested_bac)) 
    
    with open('data/compound_relatons_with_search_terms.csv','w') as file:
        file.write(str(relation_with_vocabs)) 
        
    # writing the output in a file
    #evidence_search_term_results, evidence_compound_bacteria_results
    write_annotation(output_file, relation_with_interested_bac,
                     annotation_results,relation_with_vocabs)
