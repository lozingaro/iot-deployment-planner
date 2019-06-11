import json

import requests
from flask import Flask, request, jsonify

from fogtorch import FogTorch

app = Flask(__name__)

zephyrus_url = 'http://127.0.0.1:9001/process'


@app.route('/api/1.0/plan', methods=['GET', 'POST'])
@app.route('/plan', methods=['GET', 'POST'])
def plan():
    ft = FogTorch.from_dict(request.get_json())
    z = ft.map_to_zephyrus()
    with requests.Session() as session:
        response = session.post(
            url=zephyrus_url,
            json=json.loads(z.to_json_string()),
            headers={'Content-type': 'application/json'}
        )
        if response.ok:
            return jsonify(response.json())


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8888, debug=True)
