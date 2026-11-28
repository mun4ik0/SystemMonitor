if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication
    from utils.style_loader import load_stylesheet
    from ui.gui import MainWindow

    app = QApplication(sys.argv)

    app.setStyleSheet(load_stylesheet())
    gui = MainWindow()
    gui.show()
    sys.exit(app.exec())