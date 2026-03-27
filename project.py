import csv
from datetime import datetime

# -----------------------------
# Patient Class
# -----------------------------
class Patient:
    def __init__(self, pid, name, age, gender):
        self.pid = pid
        self.name = name
        self.age = age
        self.gender = gender
        self.ward = None
        self.admission_date = None
        self.discharge_date = None

    def admit(self, ward):
        self.ward = ward
        self.admission_date = datetime.now()

    def discharge(self):
        self.discharge_date = datetime.now()

    def display(self):
        print(f"ID: {self.pid}, Name: {self.name}, Age: {self.age}, Gender: {self.gender}, Ward: {self.ward}")

# -----------------------------
# Hospital System
# -----------------------------
class HPRS:
    def __init__(self):
        self.patients = {}

    # Add Patient
    def add_patient(self):
        pid = input("Enter Patient ID: ")
        if pid in self.patients:
            print("Patient ID already exists!")
            return

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender: ")

        if age <= 0:
            print("Invalid age!")
            return

        patient = Patient(pid, name, age, gender)
        self.patients[pid] = patient
        print("Patient added successfully!")

    # Display Patients
    def display_patients(self):
        if not self.patients:
            print("No patients found!")
            return

        for p in self.patients.values():
            p.display()

    # Search Patient
    def search_patient(self):
        pid = input("Enter Patient ID: ")
        if pid in self.patients:
            self.patients[pid].display()
        else:
            print("Patient not found!")

    # Admit Patient
    def admit_patient(self):
        pid = input("Enter Patient ID: ")
        if pid not in self.patients:
            print("Patient not found!")
            return

        ward = input("Enter Ward (General/ICU/Private): ")
        self.patients[pid].admit(ward)
        print("Patient admitted!")

    # Discharge Patient
    def discharge_patient(self):
        pid = input("Enter Patient ID: ")
        if pid not in self.patients:
            print("Patient not found!")
            return

        self.patients[pid].discharge()
        print("Patient discharged!")

    # Save to CSV
    def save_data(self):
        with open("patients.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age", "Gender", "Ward"])

            for p in self.patients.values():
                writer.writerow([p.pid, p.name, p.age, p.gender, p.ward])

        print("Data saved to CSV!")

# -----------------------------
# Main Menu
# -----------------------------
def main():
    system = HPRS()

    while True:
        print("\n--- Hospital Patient Record System ---")
        print("1. Add Patient")
        print("2. Display Patients")
        print("3. Search Patient")
        print("4. Admit Patient")
        print("5. Discharge Patient")
        print("6. Save Data")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            system.add_patient()
        elif choice == "2":
            system.display_patients()
        elif choice == "3":
            system.search_patient()
        elif choice == "4":
            system.admit_patient()
        elif choice == "5":
            system.discharge_patient()
        elif choice == "6":
            system.save_data()
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()