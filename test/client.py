import json

import requests

url = 'http://127.0.0.1:8888/plan'

base_project_path = '/Users/zingaro/Developer/python/foehn'
fogtorch_input_path = base_project_path + '/data/fogtorch_input.json'

if __name__ == '__main__':
    with requests.Session() as session:
        with open(fogtorch_input_path, 'r') as infile:
            response = session.post(
                url=url,
                json=json.loads(infile.read()),
                headers={'Content-type': 'application/json'}
            )
        if response.ok:
            print(response.json())
