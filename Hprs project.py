# ===== HOSPITAL PATIENT RECORD SYSTEM (HPRS) =====

import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# ================== CLASSES ==================
class Patient:
    def __init__(self, pid, name, age, gender, ward):
        self.pid = pid
        self.name = name
        self.age = age
        self.gender = gender
        self.ward = ward

    def display(self):
        print(f"{self.pid}\t{self.name}\t{self.age}\t{self.gender}\t{self.ward}")


# ================== FILE FUNCTIONS ==================
def save_patient(p):
    with open("patients.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([p.pid, p.name, p.age, p.gender, p.ward])


def load_patients():
    if not os.path.exists("patients.csv"):
        print("No patient records found.")
        return

    print("\n----- Patient Records -----")
    print("ID\tName\tAge\tGender\tWard")

    with open("patients.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print("\t".join(row))


def generate_bill():
    pid = input("Enter Patient ID: ")

    try:
        amount = float(input("Enter Bill Amount: "))
    except:
        print("Invalid amount!")
        return

    with open("billing.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([pid, amount])

    print("Bill saved successfully!")


# ================== CORE FUNCTIONS ==================
patients = []

def add_patient():
    pid = input("Enter ID: ")
    name = input("Enter Name: ")

    try:
        age = int(input("Enter Age: "))
    except:
        print("Invalid age!")
        return

    gender = input("Enter Gender (M/F): ").upper()

    if age <= 0:
        print("Invalid age!")
        return

    if gender not in ["M", "F"]:
        print("Invalid gender!")
        return

    ward = input("Enter Ward (General/ICU/Private): ")

    p = Patient(pid, name, age, gender, ward)
    patients.append(p)
    save_patient(p)

    print("✅ Patient added successfully!")


def display_patients():
    if not patients:
        print("No patients in memory.")
        return

    print("\n----- Current Patients -----")
    print("ID\tName\tAge\tGender\tWard")
    for p in patients:
        p.display()


def search_patient():
    sid = input("Enter Patient ID: ")

    for p in patients:
        if p.pid == sid:
            print("\nPatient Found:")
            p.display()
            return

    print("❌ Patient not found.")


# ================== ANALYTICS ==================
def stay_analysis():
    stays = np.array([3, 5, 2, 4, 6])
    print("\nAverage Stay:", round(np.mean(stays), 2), "days")


def billing_analysis():
    if not os.path.exists("billing.csv"):
        print("No billing data available.")
        return

    df = pd.read_csv("billing.csv", names=["pid", "amount"])

    print("\nTotal Billing:", df["amount"].sum())
    print("\nBilling Records:")
    print(df)


# ================== VISUALIZATION ==================
def show_chart():
    wards = ["General", "ICU", "Private"]
    counts = [10, 5, 7]

    plt.figure()
    plt.bar(wards, counts)
    plt.title("Ward Occupancy")
    plt.xlabel("Ward Type")
    plt.ylabel("Patients")

    plt.savefig("chart.png")
    plt.show()

    print("📊 Chart saved as chart.png")


# ================== MAIN MENU ==================
def menu():
    while True:
        print("\n===== HPRS MENU =====")
        print("1. Add Patient")
        print("2. Display Patients")
        print("3. Search Patient")
        print("4. Load Patients from CSV")
        print("5. Generate Bill")
        print("6. Stay Analysis")
        print("7. Billing Analysis")
        print("8. Show Chart")
        print("9. Exit")

        try:
            choice = int(input("Enter choice: "))
        except:
            print("❌ Enter a valid number!")
            continue

        if choice == 1:
            add_patient()
        elif choice == 2:
            display_patients()
        elif choice == 3:
            search_patient()
        elif choice == 4:
            load_patients()
        elif choice == 5:
            generate_bill()
        elif choice == 6:
            stay_analysis()
        elif choice == 7:
            billing_analysis()
        elif choice == 8:
            show_chart()
        elif choice == 9:
            print("Exiting system...")
            break
        else:
            print("Invalid choice!")


# ================== RUN ==================
menu()