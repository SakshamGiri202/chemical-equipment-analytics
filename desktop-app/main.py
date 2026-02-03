import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QStackedWidget, QMessageBox
from PyQt5.QtCore import Qt
from ui.login_dialog import LoginDialog
from ui.main_window import MainWindow
from services.api_service import APIService


class ChemicalEquipmentApp(QApplication):
    def __init__(self, argv):
        super().__init__(argv)
        self.api_service = APIService()
        self.main_window = None
        self.login_dialog = None

        self.setStyle("Fusion")

        self.show_login()

    def show_login(self):
        self.login_dialog = LoginDialog(self.api_service, self.on_login_success)
        self.login_dialog.show()

    def on_login_success(self):
        if self.login_dialog:
            self.login_dialog.close()

        self.main_window = MainWindow(self.api_service, self.on_logout)
        self.main_window.show()

    def on_logout(self):
        if self.main_window:
            self.main_window.close()

        self.api_service.clear_tokens()
        self.show_login()


def main():
    app = ChemicalEquipmentApp(sys.argv)

    try:
        sys.exit(app.exec_())
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()
