from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QLineEdit, QStyle
from PyQt6 import uic
from PyQt6.QtCore import Qt
import sys, webbrowser, models, webview, dialog

def run_games(window_title, target):
    web_window = webview.create_window(window_title, target)
    webview.start()

current_user = None


class Login(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Login.ui", self)
        self.btn_login.clicked.connect(self.show_main)
        self.btn_register.clicked.connect(self.show_register)
        self.msg_box = QMessageBox()
        self.btn_password.clicked.connect(self.showhide_password)

    def show_main(self):
        global current_user
        username = self.txt_username.text()
        password = self.txt_password.text()
        check_box = self.check_term.isChecked()
        if username == 'admin' and password == 'admin' and check_box:
            current_user = 'admin'
            main.btn_purchase.show()
            main.btn_manage.show()
            main.user_label.setStyleSheet("color: red")
            self.close()
        elif check_box and database.check_login(username, password):
            current_user = username
            main.btn_purchase.hide()
            main.btn_manage.hide()
            main.user_label.setStyleSheet("color: white")
        else:
            self.msg_box.setText("Vui lòng nhập lại thông tin của bạn và chấp nhận điều khoản")
            icon = self.msg_box.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxWarning)
            self.msg_box.setIconPixmap(icon.pixmap(64, 64))
            self.msg_box.exec()
            return
        main.user_label.setText(current_user)
        self.txt_password.clear()
        main.show()
        self.close()

    def show_register(self):
        register.show()
        self.close()

    def showhide_password(self):
        if self.btn_password.isChecked():
            self.txt_password.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.txt_password.setEchoMode(QLineEdit.EchoMode.Password)


class Register(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Register.ui", self)
        self.btn_login.clicked.connect(self.show_login)
        self.btn_register.clicked.connect(self.check_register)
        self.msg_box = QMessageBox()
        self.btn_password.clicked.connect(lambda: self.showhide_password(self.btn_password, self.txt_password))
        self.btn_password_2.clicked.connect(lambda: self.showhide_password(self.btn_password_2, self.txt_password_2))

    def show_login(self):
        login.show()
        self.close()

    def check_register(self):
        global current_user
        username = self.txt_username.text()
        password = self.txt_password.text()
        password_2 = self.txt_password_2.text()
        check_box = self.check_term.isChecked()
        if username == 'admin':
            self.msg_box.setText("Không thể lấy tên tài khoản là admin")
            icon = self.msg_box.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxCritical)
            self.msg_box.setIconPixmap(icon.pixmap(64, 64))
            self.msg_box.exec()
            return
        elif len(username) > 8:
            self.msg_box.setText("Tên tài khoản quá dài (> 8 ký tự)")
            icon = self.msg_box.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxWarning)
            self.msg_box.setIconPixmap(icon.pixmap(64, 64))
            self.msg_box.exec()
            return
        elif database.username_exists(username):
            self.msg_box.setText("Tên tài khoản đã tồn tại!")
            icon = self.msg_box.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxWarning)
            self.msg_box.setIconPixmap(icon.pixmap(64, 64))
            self.msg_box.exec()
            return
        elif username and password == password_2 and check_box:
            current_user = username
            database.add_item({"username":username, "password":password})
            self.txt_username.clear()
            self.txt_password.clear()
            self.txt_password_2.clear()
            self.msg_box.setText("Đăng ký thành công")
            icon = self.msg_box.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxInformation)
            self.msg_box.setIconPixmap(icon.pixmap(64, 64))
            self.msg_box.exec()
            main.show()
            main.listWidget.addItem(username)
            main.btn_manage.hide()
            main.user_label.setText(username)
            main.user_label.setStyleSheet("color: white")
            main.btn_purchase.hide()
            self.close()
        else:
            self.msg_box.setText("Vui lòng nhập lại thông tin của bạn và chấp nhận điều khoản")
            icon = self.msg_box.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxWarning)
            self.msg_box.setIconPixmap(icon.pixmap(64, 64))
            self.msg_box.exec()
            return

    def showhide_password(self, btn, txt):
        if btn.isChecked():
            txt.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            txt.setEchoMode(QLineEdit.EchoMode.Password)


class Main(QMainWindow):
    def __init__(self, parent:QApplication):
        super(Main, self).__init__()
        self.app = parent
        self.ui = uic.loadUi("MainWindow.ui", self)
        self.database = database

        self.stackedWidget.setCurrentIndex(0)
        self.btn_about.clicked.connect(self.show_info)
        self.btn_home.clicked.connect(lambda: self.show_pages(0))
        self.btn_purchase.clicked.connect(lambda: self.show_pages(1))
        self.btn_manage.clicked.connect(lambda: self.show_pages(2))
        self.btn_logout.clicked.connect(self.show_login)
        self.btnsearch.clicked.connect(self.search_games)
        self.txt_search.textChanged.connect(self.search_games)
        buttons = [
            (self.btn_play_roblox, 0),
            (self.btn_play_minecraft, 1),
            (self.btn_play_apex, 2),
            (self.btn_play_league, 3),
            (self.btn_play_fortnite, 4),
            (self.btn_play_counter, 5),
            (self.btn_play_geometry, 6),
            (self.btn_play_devil, 7),
            (self.btn_play_2048, 8),
            (self.btn_play_osu, 9)
        ]

        for btn, index in buttons:
            btn.clicked.connect(lambda _, i=index: self.show_detail(i))

        self.btn_buy_minecraft.clicked.connect(lambda: webbrowser.open(
            "https://www.minecraft.net/en-us/store/minecraft-java-bedrock-edition-pc"))
        self.btn_buy_roblox.clicked.connect(lambda: webbrowser.open("https://shop.vnggames.com/vn/game/roblox"))
        self.btn_buy_apex.clicked.connect(lambda: webbrowser.open("https://store.ea.com/apex-legends/en"))
        self.btn_buy_league.clicked.connect(lambda: webbrowser.open("https://lolskinstore.com/store/"))
        self.games = [
                ("roblox", self.frame),
                ("minecraft", self.frame_2),
                ("apex legends", self.frame_10),
                ("league of legends", self.frame_11),
                ("fortnite", self.frame_13),
                ("counter strike 2", self.frame_12),
                ("geometry dash", self.frame_3),
                ("level devil", self.frame_4),
                ("2048", self.frame_14),
                ("osu!", self.frame_15),
        ]
        self.setup_CRUD()

    def search_games(self):
        keyword = self.txt_search.toPlainText().strip().lower()
        count = 0
        for name, card in self.games:
            self.gridLayout_2.removeWidget(card)
            match = keyword in name
            card.setVisible(match)
            if match:
                self.gridLayout_2.addWidget(card, count // 2, count % 2)
                count += 1

    def setup_CRUD(self):
        user_titles = self.database.get_name_list()
        self.ui.listWidget.addItems(user_titles)
        self.ui.listWidget.setCurrentRow(0)
        self.ui.btn_add.clicked.connect(self.add)
        self.ui.btn_remove.clicked.connect(self.delete)
        self.ui.btn_edit.clicked.connect(self.edit)

    def add(self):
        current = self.ui.listWidget.currentRow()
        add_dialog = dialog.UserDialog()
        if add_dialog.exec():
            inputs = add_dialog.return_inputs()
            self.ui.listWidget.insertItem(current, inputs["username"])
            self.database.add_item(inputs)

    def edit(self):
        current = self.ui.listWidget.currentRow()
        item = self.ui.listWidget.item(current)
        if item is None:
            return
        item_title = item.text()
        edit_item = self.database.get_first_item_by_title(item_title)
        if item is not None:
            edit_dialog = dialog.UserDialog(edit_item)
            if edit_dialog.exec():
                inputs = edit_dialog.return_inputs()
                self.database.edit_item(item_title, inputs)
                item.setText(inputs["username"])


    def delete(self):
        current = self.ui.listWidget.currentRow()
        item = self.ui.listWidget.item(current)

        if item is not None:
            item_title = item.text()
            choice = QMessageBox.question(self, "Remove user",
                            "Do you want to remove this user?",
                            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if choice == QMessageBox.StandardButton.Yes:
                item = self.ui.listWidget.takeItem(current)
                self.database.delete_item(item_title)

    def show_info(self):
        about.show()

    def show_login(self):
        login.show()
        self.show_pages(0)
        self.close()

    def show_detail(self, tab_index):
        detail.show()
        detail.stackedWidget.setCurrentIndex(tab_index)
        self.close()

    def show_pages(self, pages):
        self.stackedWidget.setCurrentIndex(pages)


class Detail(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Detail.ui", self)
        self.btnback.clicked.connect(self.show_main)

        self.install(self.btn_install_roblox, "https://roblox.vnggames.com/", "https://www.roblox.com/download")
        self.install(self.btn_install_minecraft, "https://www.minecraft.net/en-us/download",
                     "https://www.minecraft.net/en-us/download")
        self.install(self.btn_install_apex, "https://www.ea.com/games/apex-legends/apex-legends",
                     "https://download.com.vn/apex-legends-cho-mac-136330")
        self.btn_install_league.clicked.connect(lambda: webbrowser.open("https://www.leagueoflegends.com/en-us/download/"))
        self.install(self.btn_install_fortnite, "https://fortnite.en.softonic.com/",
                     "https://fortnite.en.softonic.com/mac")
        self.install(self.btn_install_counter, "https://counter-strike-2.en.softonic.com/",
                     "https://counter-strike-2.en.softonic.com/mac")
        self.install(self.btn_install_osu, "https://osu.ppy.sh/home/download", "https://osu.ppy.sh/home/download")
        self.btn_run_geometry.clicked.connect(lambda: run_games("Geometry Dash", "https://geometrydash-pc.com/"))
        self.btn_run_devil.clicked.connect(lambda: run_games("Level Devil", "https://playleveldevil.com/play/"))
        self.btn_run_2048.clicked.connect(lambda: run_games("2048", "https://play2048.co/"))

        self.learn(self.btn_learn_roblox, "https://roblox.vnggames.com/")
        self.learn(self.btn_learn_minecraft, "https://www.minecraft.net/en-us")
        self.learn(self.btn_learn_apex, "https://www.ea.com/games/apex-legends/apex-legends/")
        self.learn(self.btn_learn_league, "https://www.leagueoflegends.com/en-us/")
        self.learn(self.btn_learn_fortnite, "https://www.fortnite.com")
        self.learn(self.btn_learn_counter, "https://www.counter-strike.net/cs2")
        self.learn(self.btn_learn_geometry, "https://www.geometrydash.com/")
        self.learn(self.btn_learn_devil, "https://playleveldevil.com/")

        buttons = [
            (self.btn_tab_roblox, 0),
            (self.btn_tab_minecraft, 1),
            (self.btn_tab_apex, 2),
            (self.btn_tab_league, 3),
            (self.btn_tab_fortnite, 4),
            (self.btn_tab_counter, 5),
            (self.btn_tab_geometry, 6),
            (self.btn_tab_devil, 7),
            (self.btn_tab_2048, 8),
            (self.btn_tab_osu, 9)
        ]

        for btn, index in buttons:
            btn.clicked.connect(lambda _, i=index: main.show_detail(i))

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.show_main()

    def show_main(self):
        main.show()
        self.close()

    def install(self, button_name, link1, link2):
        if sys.platform == 'win32':
            button_name.clicked.connect(lambda: webbrowser.open(link1))
        else:
            button_name.clicked.connect(lambda: webbrowser.open(link2))

    def learn(self, btn_name, url):
        btn_name.clicked.connect(lambda: webbrowser.open(url))


class About(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Info.ui", self)
        self.btn_github.clicked.connect(lambda: webbrowser.open("https://github.com/phambinhminh187/game-store-experiment"))

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()


if  __name__ == '__main__':
    app = QApplication(sys.argv)
    with open("style.qss", "r", encoding="utf-8") as qss_file:
        app.setStyleSheet(qss_file.read())
    database = models.User_list()
    database.load_data()
    login = Login()
    register = Register()
    main = Main(app)
    detail = Detail()
    about = About()
    login.show()
    sys.exit(app.exec())
