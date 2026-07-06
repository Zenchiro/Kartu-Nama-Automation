import json
import os
import csv

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QVBoxLayout,
    QMessageBox
)


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kartu Nama Automation")
        self.resize(500, 350)

        self.branch_data = self.load_branches()

        self.setup_ui()

    def load_branches(self):
        with open("database/branch.json", "r", encoding="utf-8") as f:
            return json.load(f)

    def setup_ui(self):

        layout = QVBoxLayout()

        # Cabang
        self.cmb_branch = QComboBox()

        for key, branch in self.branch_data.items():
            display = f"{branch['kode']} - {branch['nama']}"
            self.cmb_branch.addItem(display, key)

        # Form Input
        self.txt_name = QLineEdit()
        self.txt_name.setPlaceholderText("Nama")

        self.txt_position = QLineEdit()
        self.txt_position.setPlaceholderText("Jabatan")

        self.txt_hp = QLineEdit()
        self.txt_hp.setPlaceholderText("HP")

        self.txt_email = QLineEdit()
        self.txt_email.setPlaceholderText("Email")

        # Button
        self.btn_generate = QPushButton("Generate CSV")
        self.btn_generate.clicked.connect(self.generate)

        # Layout
        layout.addWidget(QLabel("Cabang"))
        layout.addWidget(self.cmb_branch)

        layout.addWidget(self.txt_name)
        layout.addWidget(self.txt_position)
        layout.addWidget(self.txt_hp)
        layout.addWidget(self.txt_email)

        layout.addWidget(self.btn_generate)

        self.setLayout(layout)

    def generate(self):

        nama = self.txt_name.text().strip()
        jabatan = self.txt_position.text().strip()
        hp = self.txt_hp.text().strip()
        email = self.txt_email.text().strip()

        if not nama:
            QMessageBox.warning(
                self,
                "Error",
                "Nama harus diisi."
            )
            return

        selected_key = self.cmb_branch.currentData()

        branch = self.branch_data[selected_key]

        os.makedirs("QR", exist_ok=True)

        base_dir = os.path.dirname(os.path.abspath(__file__))

        qr_path = os.path.join(
            base_dir,
            "QR",
            f"QR_{selected_key}.png"
            )

        os.makedirs("CSV", exist_ok=True)

        filename = f"{selected_key}_{nama}.csv"
        
# CSV PATH

        csv_path = os.path.join(
            "CSV",
            filename
        )

        with open(
            csv_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "nama",
                "jabatan",
                "hp",
                "email",
                "alamat1",
                "alamat2",
                "phone",
                "hotline",
                "@qr"
            ])

            writer.writerow([
                nama,
                jabatan,
                hp,
                email,
                branch["alamat1"],
                branch["alamat2"],
                branch["phone"],
                branch["hotline"],
                qr_path
            ])

        QMessageBox.information(
            self,
            "Berhasil",
            f"CSV berhasil dibuat:\n{filename}"
        )
