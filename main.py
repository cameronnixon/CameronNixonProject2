from logic import *

def main() -> None:
    """Opens the main window"""
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()



if __name__ == "__main__":
    main()