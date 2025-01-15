
"""
This module is used to call the api

"""

def get_relation(session, url, payload, concepts_str):
    """Fetches the relations for the given concept IDs."""

    payload['concept_id'] = concepts_str
    # payload['vocab_ids'] = ",".join(object_str)

    results = session.post(url + "concept/relations/", payload)

    relation = results.json()['result']['relations']

    return relation


def get_annotation(session, url, payload, ret_max, ids):
    """Fetches the annotations for the given IDs."""
    
    payload['retmax'] = ret_max
    payload['concept_ids'] = ",".join(ids)
    results = session.post(url + "conceptset/annotation/",
                           payload)
    js = results.json()
    annotation = js['result']['annotation']

    return annotation


def post_enrichment(session, url, payload, concept_ids):
    payload['concept_ids'] = ','.join(concept_ids)
    # print(payload['concept_ids'])
    enrichment = session.post(url + "conceptset/enrichment/",
                              payload)
    js_result = enrichment.json()
    enrich = js_result['result']['enrichment']
    return enrich


def get_concept_search(session, url, api_key, search_item):
    params = {
        'terms': ",".join(search_item),
        'apikey': api_key
    }
    results = session.get(url + "concept/search/", params=params)
    js_result = results.json()
    search_result = js_result['result']
    # print(search_result)
    return search_result


def post_refset_concepts(session, url, payload, pmids):
    payload['pmids'] = ",".join(pmids)
    pmid2concept = session.post(url, "refset/concepts/", payload)
    # print(pmid2concept.status_code)
    js_result = pmid2concept.json()
    concept_result = js_result['result']['pmid2concept'].values()
    return concept_result


def post_refset_concepts(session, url, payload, pmids):

    payload['pmids'] = ",".join(pmids)
    pmid2concept_response = session.post(url, "refset/concepts/", payload)

    # print(f"Response Status Code: {pmid2concept_response.status_code}")
    if pmid2concept_response.status_code != 200:
        # print(f"Error: Received status code {
            #   pmid2concept_response.status_code}")
        # print(f"Response Content: {pmid2concept_response.text}")
        return None
    try:
        js_result = pmid2concept_response.json()
        concept_result = js_result['result']['pmid2concept'].values()
        return concept_result
    except ValueError as e:
        # print(f"Error decoding JSON: {e}")
        # print(f"Response Content: {pmid2concept_response.text}")
        return None


def get_refset_concepts(session, url, api_key, pmids):
    params = {
        'pmids': ",".join(pmids),
        'apikey': api_key
    }
    # print(params['pmids'])
    results = session.get(url + "refset/concepts/", params=params)
    js_result = results.json()
    concept_result = js_result['result']['pmid2concept'].values()
    # print(search_result)
    return concept_result


# def get_conceptset_relation(session, url, payload, concepts_str, object_str):
#     """Fetches the relations for the given concept IDs."""

#     # if isinstance(concepts_str, list):
#     payload['retmax'] = 100000000
#     payload['concept_ids_subject'] = ','.join(concepts_str)
#     # else:
#         # payload['concept_ids_subject'] = concepts_str
#     # if isinstance(concepts_str, list):
#     payload['concept_ids_target'] = ','.join(object_str)
#     # else:
#     #     payload['concept_ids_target'] = object_str

#     # print(payload['concept_ids_subject'], payload['concept_ids_target'])
#     results = session.post(url + "conceptset/relations/", payload)

#     # print(results.json())
#     relation = results.json()['result']["relations"]

#     return relation


def get_refset_free_search_pmids(session, url, api_key, search_item):
    params = {
        'terms': search_item,
        'apikey': api_key
    }
    results = session.get(url + "refset/free_search/", params=params)
    js_result = results.json()
    search_result = js_result['result']['pmids']
    # print(search_result)
    return search_result


def get_evidence(session, url, payload, subject, object):
    payload['subject'] = ",".join(subject)
    payload['object'] = ",".join(object)

    results = session.post(url + "relation/evidence/", payload)
    js_result = results.json()
    evidence = js_result['result']['evidence']
    return evidence

def get_api_concepsets_relations(session, url, api_key, concepts_list, target_list=None, vocab_ids=None):
    params ={}
    if target_list:
        params['concept_ids_target'] = ','.join(target_list)
    if vocab_ids:
        params['vocab_ids'] = ','.join(vocab_ids)
    params['concept_ids_subject'] =  ','.join(concepts_list)
    # print(params['pmids'])
    response = session.get(url + "conceptset/relations/", params=params)
    data = response.json()
    relations = data['result'].get("relations", [])
    # print(search_result)
    return 
def get_relation(session, url, payload, concepts_str):
    """Fetches the relations for the given concept IDs."""

    payload['concept_id'] = concepts_str
    # payload['vocab_ids'] = ",".join(object_str)

    results = session.post(url + "concept/relations/", payload)

    relation = results.json()['result']['relations']

    return relation


def get_annotation(session, url, payload, ret_max, ids):
    """Fetches the annotations for the given IDs."""
    payload['retmax'] = ret_max
    payload['concept_ids'] = ",".join(ids)
    results = session.post(url + "conceptset/annotation/",
                           payload)
    js = results.json()
    annotation = js['result']['annotation']

    return annotation


def post_enrichment(session, url, payload, concept_ids):
    payload['concept_ids'] = ','.join(concept_ids)
    # print(payload['concept_ids'])
    enrichment = session.post(url + "conceptset/enrichment/",
                              payload)
    js_result = enrichment.json()
    enrich = js_result['result']['enrichment']
    return enrich


def get_concept_search(session, url, api_key, search_item):
    params = {
        'terms': ",".join(search_item),
        'apikey': api_key
    }
    results = session.get(url + "concept/search/", params=params)
    js_result = results.json()
    search_result = js_result['result']
    # print(search_result)
    return search_result


def post_refset_concepts(session, url, payload, pmids):
    payload['pmids'] = ",".join(pmids)
    pmid2concept = session.post(url, "refset/concepts/", payload)
    # print(pmid2concept.status_code)
    js_result = pmid2concept.json()
    concept_result = js_result['result']['pmid2concept'].values()
    return concept_result


def post_refset_concepts(session, url, payload, pmids):

    payload['pmids'] = ",".join(pmids)
    pmid2concept_response = session.post(url, "refset/concepts/", payload)

    # print(f"Response Status Code: {pmid2concept_response.status_code}")
    if pmid2concept_response.status_code != 200:
        # print(f"Error: Received status code {
        #       pmid2concept_response.status_code}")
        # print(f"Response Content: {pmid2concept_response.text}")
        return None
    try:
        js_result = pmid2concept_response.json()
        concept_result = js_result['result']['pmid2concept'].values()
        return concept_result
    except ValueError as e:
        # print(f"Error decoding JSON: {e}")
        # print(f"Response Content: {pmid2concept_response.text}")
        return None


def get_refset_concepts(session, url, api_key, ret_max, pmids):
    params = {
        'pmids': ",".join(pmids),
        'retmax': ret_max,
        'apikey': api_key
    }
    # print(params['pmids'])
    results = session.get(url + "refset/concepts/", params=params)
    js_result = results.json()
    concept_result = list(js_result['result']['pmid2concept'].values())
    # print(search_result)
    return concept_result


# def get_conceptset_relation(session, url, payload, concepts_str, object_str):
#     """Fetches the relations for the given concept IDs."""

#     # if isinstance(concepts_str, list):
#     payload['retmax'] = 100000000
#     payload['concept_ids_subject'] = ','.join(concepts_str)
#     # else:
#         # payload['concept_ids_subject'] = concepts_str
#     # if isinstance(concepts_str, list):
#     payload['concept_ids_target'] = ','.join(object_str)
#     # else:
#     #     payload['concept_ids_target'] = object_str

#     # print(payload['concept_ids_subject'], payload['concept_ids_target'])
#     results = session.post(url + "conceptset/relations/", payload)

#     # print(results.json())
#     relation = results.json()['result']["relations"]

#     return relation


def get_refset_free_search_pmids(session, url, api_key, ret_max,search_item):
    
    """ This is the get api for refset free search. this search the whole pubmed id"""
    params = {
        'terms': search_item,
        'retmax': ret_max,
        'apikey': api_key
    }
    results = session.get(url + "refset/free_search/", params=params)
    js_result = results.json()
    search_result = js_result['result']['pmids']
    return search_result

def get_evidence(session, url, api_key, ret_max, subject, object):
    params = {
        'subject': ",".join(subject),
        'object': ",".join(object),
        'retmax': ret_max,
        'apikey': api_key
    }
    results = session.get(url + "relation/evidence/", params=params)
    js_result = results.json()
    evidence = js_result['result']['evidence']
    return evidence

def get_api_concepsets_relations(session, url, api_key, ret_max, concepts_list, target_list=None, vocab_ids=None):
    """ This is the get api to get the relations of conceptset"""
    params ={}
    params['retmax'] = ret_max
    params['apikey'] = api_key
    if target_list:
        params['concept_ids_target'] = ','.join(target_list)
    if vocab_ids:
        params['vocab_ids'] = ','.join(vocab_ids)
    params['concept_ids_subject'] =  ','.join(concepts_list)
    # print(params['pmids'])
    response = session.get(url + "conceptset/relations/", params=params)
    data = response.json()
    relations = data['result']["relations"]
    # print(search_result)
    return relations


def get_api_relation_evidence(session, url, api_key, ret_max, subject_id, object_id, ordering):
    """ This is the get api to get the relations of conceptset"""
    params ={}
    params['retmax'] = ret_max
    params['apikey'] = api_key
    params['subject'] = subject_id
    params['object'] = object_id
    params['ordering'] =  ordering
    response = session.get(url + "relation/evidence/", params=params)
    data = response.json()
    evidence = data['result']['evidence']
    return evidence

def get_conceptset_relation(session, url, payload, concepts_list, target_list=None, vocab_ids=None):
    """Fetches the relations for the given concept IDs."""
    payload['retmax'] = 100000000
    # if isinstance(concepts_str, list):
    payload['concept_ids_subject'] = ','.join(concepts_list)
    if target_list:
        payload['concept_ids_target'] = ','.join(target_list)
    # else:
    #     payload['concept_ids_subject'] = concepts_str
    # if isinstance(concepts_str, list):
    if vocab_ids:
        payload['vocab_ids'] = ','.join(vocab_ids)


    all_relations = []

        
    response = session.post(url + "conceptset/relations/", payload)

    data = response.json()
    relations = data['result'].get("relations", [])
    # print(len(relations))
    all_relations.extend(relations)

    return all_relations






def get_conceptset_relation(session, url, payload, concepts_list, target_list=None, vocab_ids=None):
    """Fetches the relations for the given concept IDs."""
    payload['retmax'] = 100000000
    # if isinstance(concepts_str, list):
    payload['concept_ids_subject'] = ','.join(concepts_list)
    if target_list:
        payload['concept_ids_target'] = ','.join(target_list)
    # else:
    #     payload['concept_ids_subject'] = concepts_str
    # if isinstance(concepts_str, list):
    if vocab_ids:
        payload['vocab_ids'] = ','.join(vocab_ids)
    # else:
    #     payload['vocab_ids'] = vocab_id

    # print(payload['concept_ids_subject'], payload['vocab_ids'])

    # print(results.text)
    # relation = results.json()['result']["relations"]

    all_relations = []
    # next_page = True
    # ret_stsart =0
    # ret_max = 10000
    # while next_page:
    #     payload['retmax'] = ret_max
    #     payload['retstart'] = ret_stsart
        
    response = session.post(url + "conceptset/relations/", payload)
    # if response.status_code != 200:
    #     print(f"Error{response.status_code}: {response.text}")
    #     break
    data = response.json()
    relations = data['result'].get("relations", [])
    # print(len(relations))
    all_relations.extend(relations)

        # next_page = data['result'].get('next')
        # if next_page:
        #     current_page += 1
        # else:
        #     break
        
        # if len(relations) < ret_max:
        #     break
        # ret_stsart+=ret_max
            

    return all_relations



def get_highlight_text(session, url, payload, pmids, concept_ids):
    
    payload['retmax'] = 100000000
    payload['pmids'] = ','.join(pmids)
    
    payload['concept_ids'] = ','.join(concept_ids)
    response = session.post(url + "refset/markup/", payload)
    
    data = response.json()
    markup_text = data['result'].get('markup', [])
    

    
def get_article_score(session, url, payload, ret_max, pmids):
    print(pmids)
    payload['retmax'] = ret_max
    payload['pmids'] = ','.join(str(pmid) for pmid in pmids)
    response = session.post(url + "refset/class_scores/", payload)
    
    data = response.json()
    classifications = data['result']['class_scores']
    return classifications
    
    