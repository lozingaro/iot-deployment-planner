import utils

base_project_path = '/Users/zingaro/Developer/python/foehn'
foehn_input_path = base_project_path + '/data/input/fogtorch_input.json'
zephyrus_input_path = base_project_path + '/data/input/zephyrus_input.json'


def main():
    foehn_input_dict = utils.parse_json(foehn_input_path)
    # util.dict_pretty_print(foehn_input_dict)
    zephyrus_input_dict = utils.parse_json(zephyrus_input_path)
    utils.dict_pretty_print(zephyrus_input_dict)


if __name__ == '__main__':
    main()