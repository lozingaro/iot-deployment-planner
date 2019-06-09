import Flask as Flask

app = Flask(__name__)

base_project_path = '/Users/zingaro/Developer/python/foehn'
foehn_input_path = base_project_path + '/data/input/fogtorch_input.json'
zephyrus_input_path = base_project_path + '/data/input/zephyrus_input.json'


@app.route('/foehn', methods=['POST'])
def foehn():
    with open('../data/zephyrus_input.json', 'r') as infile:
        z = Zephyrus.from_dict(json.loads(infile.read()))
    with open('../data/fogtorch_input.json', 'r') as infile:
        ft = FogTorch.from_dict(json.loads(infile.read()))
