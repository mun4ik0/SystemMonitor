import psutil
from PySide6.QtWidgets import (QWidget,
                               QVBoxLayout,
                               QProgressBar,
                               QLabel,
                               QMainWindow,
                               QFrame,
                               QHBoxLayout)

from PySide6.QtCore import QTimer


class StateCard(QFrame):
    def __init__(self, title : str):
        super().__init__()
        self.setObjectName("StateCard")
        layout = QVBoxLayout(self)
        top_row = QHBoxLayout()

        self.title = QLabel(title)
        self.title.setObjectName("CardTitle")
        self.val_label = QLabel("0%")
        self.val_label.setObjectName("CardValue")

        top_row.addWidget(self.title)
        top_row.addStretch()
        top_row.addWidget(self.val_label)

        self.bar = QProgressBar()
        self.bar.setRange(0,100)
        self.bar.setProperty("state","normal")

        layout.addLayout(top_row)
        layout.addWidget(self.bar)

    def update_value(self, value : float) -> None:
        int_val = int(value)
        self.val_label.setText(f"{value:.1f}%")
        self.bar.setValue(int_val)

        if value > 85:
            new_state = "danger"
        elif value > 60:
            new_state = "warning"
        else:
            new_state = "normal"

        if self.bar.property("state") != new_state:
            self.bar.setProperty("state", new_state)
            self.bar.style().unpolish(self.bar)
            self.bar.style().polish(self.bar)



class DiskStateCard(StateCard):
    def __init__(self, path : str = "C:\\"):
        super().__init__(path)
        self.path = path

    def update_disk_value(self) -> None:
        disk = psutil.disk_usage(self.path)
        gb = 1024 ** 3
        # self.val_label.setText(f"{disk.free / gb:.2f} / {disk.total / gb:.2f}")
        # self.bar.setValue(int(disk.used / gb))
        super().update_value(disk.percent)

        used_gb = disk.used / gb
        total_gb = disk.total / gb
        self.val_label.setText(f"{used_gb:.1f} / {total_gb:.1f} GB ({(total_gb - used_gb):.1f} GB free)")


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("System monitor")
        self.resize(300,400)

        central = QWidget()
        layout = QVBoxLayout(central)

        self.cpu_card = StateCard("CPU")
        self.ram_card = StateCard("RAM")
        self.disk_card = DiskStateCard()
        layout.addWidget(self.cpu_card)
        layout.addWidget(self.ram_card)
        layout.addWidget(self.disk_card)
        layout.addStretch()

        self.setCentralWidget(central)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_data)
        self.timer.start(1000)
        self.refresh_data()


    def refresh_data(self):
        self.cpu_card.update_value(psutil.cpu_percent())
        self.ram_card.update_value(psutil.virtual_memory().percent)
        self.disk_card.update_disk_value()