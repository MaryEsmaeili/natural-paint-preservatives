"""
This module is used to establish connections with the server

"""
import requests

def session_start(api_key, base_url, refer_url):
    """Initializes the session and sets up the necessary headers and tokens."""

    session = requests.Session()

    session.headers['referer'] = refer_url

    session.get(base_url + "start/")

    payload = {'apikey': api_key,
               'csrfmiddlewaretoken': session.cookies.get_dict()['csrftoken']}
    return session, payload
