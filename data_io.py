import json


def load_json_data():
    user_dict_data = list()
    try:
        with open("data.json", "r") as json_in:
            json_data = json.load(json_in)
            user_dict_data.extend(json_data)
            return user_dict_data
    except FileNotFoundError:
        return []

def write_json_data(json_data):
    with open("data.json", "w") as json_out:
        json.dump(json_data, json_out)
