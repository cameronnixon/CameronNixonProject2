from PyQt6.QtWidgets import *
from gui import *
import csv

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        """Initializes the main window"""
        super().__init__()
        self.setupUi(self)
        self.submit_button.clicked.connect(lambda: self.submit())
        self.clear_button.clicked.connect(lambda: self.clear())

    def submit(self) -> None:
        """Submits the form"""
        if not self.valid_name():
            return

        if not self.valid_email():
            return

        if not self.valid_phone_number():
            return

        if self.duplicate():
            return
        self.save()
        
    def valid_name(self) -> bool:
        """Checks if the name is valid"""
        first_name = self.first_name_entry.text().strip()
        if first_name == "":
            self.error_message_label.setText("Please enter a first name!")
            return False

        last_name = self.last_name_entry.text().strip()
        if last_name == "":
            self.error_message_label.setText("Please enter a last name!")
            return False
        return True


    def valid_email(self) -> bool:
        """Checks if the email is valid"""
        email = self.email_entry.text().strip()
        if email == "":
            self.error_message_label.setText("Please enter a valid email!")
            return False
        if "@" not in email:
            self.error_message_label.setText("Please enter a valid email!")
            return False
        return True

    def valid_phone_number(self) -> bool:
        """Checks if the phone number is valid"""
        phone_number = self.phone_number_entry.text().strip()
        if phone_number == "":
            self.error_message_label.setText("Please enter a valid phone number!")
            return False
        if not phone_number.isdigit():
            self.error_message_label.setText("Phone number must include only numbers!")
            return False
        if len(phone_number) != 10:
            self.error_message_label.setText("Please enter a valid phone number!")
            return False
        return True

    def duplicate(self) -> bool:
        """Checks if the email is already entered"""
        email = self.email_entry.text().strip().lower()
        try:
            with open("giveaway.csv", "r", newline="") as csvfile:
                reader = csv.reader(csvfile)
                for row in reader:
                    if len(row) >= 3 and row[2].strip().lower() == email:
                        self.error_message_label.setText("This email has already been entered!")
                        return True
        except FileNotFoundError:
            return False
        return False

    def save(self) -> None:
        """Saves the giveaway information"""
        first_name = self.first_name_entry.text().strip()
        last_name = self.last_name_entry.text().strip()
        email = self.email_entry.text().strip()
        phone_number = self.phone_number_entry.text().strip()

        with open("giveaway.csv", "a", newline="") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([first_name, last_name, email, phone_number])

        self.error_message_label.setText("Entry submitted successfully!")
        self.clear()

    def clear(self) -> None:
        """Clears the form"""
        self.first_name_entry.clear()
        self.last_name_entry.clear()
        self.email_entry.clear()
        self.phone_number_entry.clear()

