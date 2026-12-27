from PyQt6 import uic
from PyQt6.QtWidgets import QDialog


class UserDialog(QDialog):
    def __init__(self, user = None):
        super().__init__()
        self.ui = uic.loadUi("User_dialog.ui", self)

        if user is not None:
            self.setWindowTitle("Edit user")
            self.ui.input_username.setText(user.username)
            self.ui.input_password.setText(user.password)
            self.ui.input_id.setValue(user.user_id)
            self.ui.input_id.setEnabled(False)
        else:
            self.setWindowTitle("Add user")

    def return_inputs(self):
        return {
            "username": self.ui.input_username.text(),
            "password": self.ui.input_password.text(),
            "user_id": self.ui.input_id.value(),
        }
