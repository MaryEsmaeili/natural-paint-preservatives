import requests
import json


def session_start(api_key, base_url, refer_url):
    """Initializes the session and sets up the necessary headers and tokens."""

    session = requests.Session()

    session.headers['referer'] = refer_url

    session.get(base_url + "start/")

    payload = {'apikey': api_key,
               'csrfmiddlewaretoken': session.cookies.get_dict()['csrftoken']}
    return session, payload


def get_relation(session, url, payload, concepts_str):
    """Fetches the relations for the given concept IDs."""

    payload['concept_ids_subject'] = concepts_str
    results = session.post(url + "conceptset/relations/", payload)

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

def get_enrichment(session, url, payload, bac_list):
    payload['concept_ids'] = ",".join(bac_list)
    print(payload['concept_ids'])

    enrichment = session.post(url + "concept_set/enrichment",
                           payload)
    js_result = enrichment.json()
    print(js_result)
    enrich = js_result['result']
    print(enrich)

def search(session,url,payload,search_item):
    params = {
        'terms': search_item,
        'apikey': api_key
    }
    results = session.get(url + "concept/search/", params=params)
    js_result = results.json()
    search_result = js_result['result']
    print(search_result)
    
    

def get_json(file_name):

    with open(file_name) as file:
        file_data = json.load(file)
    return file_data


if __name__ == '__main__':

    app_json = get_json('application.json')

    api_key = app_json['api_key']
    url = app_json['url']
    refer_url = app_json['refer_url']
    concepts_str = app_json['concepts_str']
    concept_ids = app_json['ids']
    file_path = app_json['output_file_path']

    session, payload = session_start(api_key, url, refer_url)

    relation = get_relation(session, url, payload, concepts_str)

    object_ids = {x['object']: 1 for x in relation}
    ids = concept_ids + list(object_ids.keys())

    annotation = get_annotation(session, url, payload, ids)
    
    with open(file_path, 'w') as file:
        header = "\t".join(['Subject', 'Object', 'Score', 'Overlap'])
        file.write(header + "\n")
        for rel in relation:
            if rel['score'] > 100 and rel['overlap'] > 10:

                line = "\t".join([
                    annotation[rel['subject']]['name'][0],
                    annotation[rel['object']]['name'][0],
                    str(rel['score']),
                    str(rel['overlap']),
                ])
                file.write(line + "\n")

    gram_negative_bac = [
    "Alcaligenes spp.",
    "Citrobacter freundii",
    "Escherichia coli",
    "Proteus mirabilis",
    "Proteus vulgaris",
    "Pseudomonas aeruginosa",
    "Pseudomonas fluorescens",
    "Pseudomonas putida"
    ]        
    search(session, url, payload, "Citrobacter freundii")
    
