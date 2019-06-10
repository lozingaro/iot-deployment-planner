from flask import Flask, request, jsonify

from fogtorch import FogTorch

app = Flask(__name__)


@app.route('/api/1.0/plan', methods=['GET', 'POST'])
@app.route('/plan', methods=['GET', 'POST'])
def plan():
    ft = FogTorch.from_dict(request.get_json())
    z = ft.map_to_zephyrus()
    z.to_json_string()
    return jsonify(ft.to_json_string())


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3330, debug=True)
