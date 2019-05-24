import json


def parse_json(file_path):
    """
    Parse a json formatted file into a Python dictionary
    :param file_path:
    :return:
    """
    with open(file_path, 'r') as f:
        res = json.loads(f.read())
    return res


def list_pretty_print(l, start):
    for e in l:
        if type(e) is dict:
            dict_pretty_print(e, start=start)
        elif type(e) is list:
            list_pretty_print(e, start=start + '\t')
        elif type(e) is str:
            pass  # print(e, end=' ')
        elif type(e) is float:
            pass  # print(e)


def dict_pretty_print(d, start = '\t'):
    for (i, j) in d.items():
        print("%s%s" % (start, i))
        if type(j) is str or type(j) is float:
            pass  # print("%s%s" % (start, j))
        elif type(j) is dict:
            dict_pretty_print(j, start=start + '\t')
        elif type(j) is list:
            list_pretty_print(j, start=start + '\t')
