
def get_relation(session, url, payload, concepts_str):
    """Fetches the relations for the given concept IDs."""

    payload['concept_id'] = concepts_str
    #payload['vocab_ids'] = ",".join(object_str)

    results = session.post(url + "concept/relations/", payload)

    relation = results.json()['result']['relations']

    return relation


def get_annotation(session, url, payload, ids):
    """Fetches the annotations for the given IDs."""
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

    print(f"Response Status Code: {pmid2concept_response.status_code}")
    if pmid2concept_response.status_code != 200:
        print(f"Error: Received status code {
              pmid2concept_response.status_code}")
        print(f"Response Content: {pmid2concept_response.text}")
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


def get_conceptset_relation(session, url, payload, concepts_str, object_str=None):
    """Fetches the relations for the given concept IDs."""

    if isinstance(concepts_str, list):
        payload['concept_ids_subject'] = ','.join(concepts_str)
    else:
        payload['concept_ids_subject'] = concepts_str
    if isinstance(concepts_str, list):
        payload['concept_ids_target'] = ','.join(object_str)
    else:
        payload['concept_ids_target'] = object_str
        
    # print(payload['concept_ids_subject'], payload['concept_ids_target'])
    results = session.post(url + "conceptset/relations/", payload)
    # print(results.json())
    relation = results.json()['result']["relations"]

    return relation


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
