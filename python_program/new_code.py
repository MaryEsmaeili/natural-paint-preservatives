import requests
session = requests.Session()
base_url = 'http://www.tenwisedev.nl:6001/mlquery/'
session.headers['referer'] = 'https://apimlqv2.tenwiseservice.nl/'
session.get(base_url + "start/")
payload = {'apikey': "students_hanze_2024!",
           'csrfmiddlewaretoken': session.cookies.get_dict()['csrftoken']}

payload['concept_ids_subject'] = "HGNC:4540,TWDIS_06685"
results = session.post(base_url + "concept/search/",
                       payload)

js = results.json()
relations = js['result']['relations']


