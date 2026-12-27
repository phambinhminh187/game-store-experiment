import data_io

class User():
    def __init__(self, username, password, user_id):
        self.username = username
        self.password = password
        self.user_id = user_id
    def update(self, new_data:dict):
        for attribute, value in new_data.items():
            if value:
                setattr(self, attribute, value)


class User_list():
    def __init__(self):
        self.user_item_list = list()
        self.user_dict_data = data_io.load_json_data()

    def load_data(self):
        for user_dict in self.user_dict_data:
            user = User(username = user_dict["username"],
                        password = user_dict["password"],
                        user_id = user_dict["user_id"])
            self.user_item_list.append(user)

    def items_to_data(self):
        json_data = list()
        for user in self.user_item_list:
            json_data.append(user.__dict__)
        return json_data

    def get_name_list(self) -> list[str]:
        return [user.username for user in self.user_item_list]

    def get_first_item_by_title(self, user_title):
        for user_item in self.user_item_list:
            if user_item.username == user_title:
                return user_item
        return None

    def add_item(self, user_dict):
        ids = [user.user_id for user in self.user_item_list]
        user_dict["user_id"] = max(ids, default=0) + 1
        new_item = User(username = user_dict["username"],
                        password = user_dict["password"],
                        user_id = user_dict["user_id"])
        self.user_item_list.append(new_item)
        self.user_dict_data.append(user_dict)
        data_io.write_json_data(self.user_dict_data)

    def edit_item(self, edit_title, new_dict):
        matched = self.get_first_item_by_title(edit_title)
        if matched:
            matched.update(new_dict)
        self.user_dict_data = self.items_to_data()
        data_io.write_json_data(self.user_dict_data)

    def delete_item(self, delete_title):
        matched = self.get_first_item_by_title(delete_title)
        if matched:
            self.user_item_list.remove(matched)
            self.user_dict_data = self.items_to_data()
            data_io.write_json_data(self.user_dict_data)

    def search_by_title(self, search_title) -> list[User]:
        matched_items = []
        for user_item in self.user_item_list:
            if search_title == user_item.username.lower():
                matched_items.append(user_item)
        return matched_items

    def find_user(self, username):
        for user in self.user_item_list:
            if user.username == username:
                return user
        return None

    def username_exists(self, username):
        return self.find_user(username) is not None

    def check_login(self, username, password):
        user = self.find_user(username)
        return user is not None and user.password == password
