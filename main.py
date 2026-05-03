from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


DATA_DIR = Path("data")
PATIENT_FILE = DATA_DIR / "patients.txt"
DOCTOR_FILE = DATA_DIR / "doctors.txt"
APPOINTMENT_FILE = DATA_DIR / "appointments.txt"
BILL_FILE = DATA_DIR / "bills.txt"
ADMIN_PIN = "1234"


@dataclass
class Patient:
    id: int
    name: str
    age: int
    gender: str
    phone: str
    address: str
    diagnosis: str


@dataclass
class Doctor:
    id: int
    name: str
    specialty: str
    phone: str
    consultation_fee: float


@dataclass
class Appointment:
    id: int
    patient_id: int
    doctor_id: int
    date: str
    time: str
    status: str


@dataclass
class Bill:
    id: int
    patient_id: int
    description: str
    amount: float
    paid: bool


class HospitalManagementSystem:
    def __init__(self) -> None:
        DATA_DIR.mkdir(exist_ok=True)
        self.patients: list[Patient] = []
        self.doctors: list[Doctor] = []
        self.appointments: list[Appointment] = []
        self.bills: list[Bill] = []
        self.load()
        if not self.doctors:
            self.seed_doctors()
            self.save_doctors()

    def run(self) -> None:
        while True:
            print("\n========== Hospital Management System ==========")
            print("1. Register patient")
            print("2. View patients")
            print("3. Search patient")
            print("4. View doctors")
            print("5. Add doctor")
            print("6. Schedule appointment")
            print("7. View appointments")
            print("8. Update appointment status")
            print("9. Create bill")
            print("10. View bills")
            print("11. Mark bill paid")
            print("0. Exit")

            choice = read_int("Choose: ")
            if choice == 1:
                self.register_patient()
            elif choice == 2:
                self.show_patients(self.patients)
            elif choice == 3:
                self.search_patient()
            elif choice == 4:
                self.show_doctors()
            elif choice == 5:
                self.add_doctor()
            elif choice == 6:
                self.schedule_appointment()
            elif choice == 7:
                self.show_appointments()
            elif choice == 8:
                self.update_appointment_status()
            elif choice == 9:
                self.create_bill()
            elif choice == 10:
                self.show_bills()
            elif choice == 11:
                self.mark_bill_paid()
            elif choice == 0:
                self.save()
                print("Goodbye.")
                return
            else:
                print("Invalid choice.")

    def load(self) -> None:
        self.load_patients()
        self.load_doctors()
        self.load_appointments()
        self.load_bills()

    def save(self) -> None:
        self.save_patients()
        self.save_doctors()
        self.save_appointments()
        self.save_bills()

    def seed_doctors(self) -> None:
        self.doctors = [
            Doctor(101, "Dr. Ayesha Khan", "Cardiology", "0300-1111111", 2500),
            Doctor(102, "Dr. Bilal Ahmed", "Orthopedics", "0300-2222222", 2000),
            Doctor(103, "Dr. Sana Malik", "Pediatrics", "0300-3333333", 1800),
            Doctor(104, "Dr. Hamza Ali", "General Medicine", "0300-4444444", 1500),
        ]

    def load_patients(self) -> None:
        if not PATIENT_FILE.exists():
            return
        for line in PATIENT_FILE.read_text(encoding="utf-8").splitlines():
            parts = line.split("|")
            if len(parts) != 7:
                continue
            self.patients.append(
                Patient(int(parts[0]), parts[1], int(parts[2]), parts[3], parts[4], parts[5], parts[6])
            )

    def load_doctors(self) -> None:
        if not DOCTOR_FILE.exists():
            return
        for line in DOCTOR_FILE.read_text(encoding="utf-8").splitlines():
            parts = line.split("|")
            if len(parts) != 5:
                continue
            self.doctors.append(Doctor(int(parts[0]), parts[1], parts[2], parts[3], float(parts[4])))

    def load_appointments(self) -> None:
        if not APPOINTMENT_FILE.exists():
            return
        for line in APPOINTMENT_FILE.read_text(encoding="utf-8").splitlines():
            parts = line.split("|")
            if len(parts) != 6:
                continue
            self.appointments.append(
                Appointment(int(parts[0]), int(parts[1]), int(parts[2]), parts[3], parts[4], parts[5])
            )

    def load_bills(self) -> None:
        if not BILL_FILE.exists():
            return
        for line in BILL_FILE.read_text(encoding="utf-8").splitlines():
            parts = line.split("|")
            if len(parts) != 5:
                continue
            self.bills.append(Bill(int(parts[0]), int(parts[1]), parts[2], float(parts[3]), parts[4] == "PAID"))

    def save_patients(self) -> None:
        lines = [
            f"{p.id}|{p.name}|{p.age}|{p.gender}|{p.phone}|{p.address}|{p.diagnosis}"
            for p in self.patients
        ]
        PATIENT_FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    def save_doctors(self) -> None:
        lines = [f"{d.id}|{d.name}|{d.specialty}|{d.phone}|{d.consultation_fee:.2f}" for d in self.doctors]
        DOCTOR_FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    def save_appointments(self) -> None:
        lines = [
            f"{a.id}|{a.patient_id}|{a.doctor_id}|{a.date}|{a.time}|{a.status}"
            for a in self.appointments
        ]
        APPOINTMENT_FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    def save_bills(self) -> None:
        lines = [
            f"{b.id}|{b.patient_id}|{b.description}|{b.amount:.2f}|{'PAID' if b.paid else 'UNPAID'}"
            for b in self.bills
        ]
        BILL_FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    def next_patient_id(self) -> int:
        return max((patient.id for patient in self.patients), default=1000) + 1

    def next_doctor_id(self) -> int:
        return max((doctor.id for doctor in self.doctors), default=100) + 1

    def next_appointment_id(self) -> int:
        return max((appointment.id for appointment in self.appointments), default=5000) + 1

    def next_bill_id(self) -> int:
        return max((bill.id for bill in self.bills), default=9000) + 1

    def find_patient(self, patient_id: int) -> Patient | None:
        return next((patient for patient in self.patients if patient.id == patient_id), None)

    def find_doctor(self, doctor_id: int) -> Doctor | None:
        return next((doctor for doctor in self.doctors if doctor.id == doctor_id), None)

    def register_patient(self) -> None:
        patient = Patient(
            id=self.next_patient_id(),
            name=read_required("Patient name: "),
            age=read_int("Age: "),
            gender=read_required("Gender: "),
            phone=read_required("Phone: "),
            address=read_required("Address: "),
            diagnosis=read_required("Diagnosis / symptoms: "),
        )
        if patient.age <= 0:
            print("Age must be positive.")
            return
        self.patients.append(patient)
        self.save_patients()
        print(f"Patient registered with ID {patient.id}.")

    def show_patients(self, patients: list[Patient]) -> None:
        if not patients:
            print("No patients found.")
            return
        print(f"{'ID':<8}{'Name':<22}{'Age':<6}{'Gender':<12}{'Phone':<16}Diagnosis")
        print("-" * 88)
        for patient in patients:
            print(
                f"{patient.id:<8}{patient.name[:21]:<22}{patient.age:<6}"
                f"{patient.gender[:11]:<12}{patient.phone[:15]:<16}{patient.diagnosis}"
            )

    def search_patient(self) -> None:
        query = read_required("Search by name, phone, or diagnosis: ").lower()
        matches = [
            patient
            for patient in self.patients
            if query in patient.name.lower()
            or query in patient.phone.lower()
            or query in patient.diagnosis.lower()
        ]
        self.show_patients(matches)

    def show_doctors(self) -> None:
        if not self.doctors:
            print("No doctors found.")
            return
        print(f"{'ID':<8}{'Name':<22}{'Specialty':<22}{'Phone':<16}Fee")
        print("-" * 78)
        for doctor in self.doctors:
            print(
                f"{doctor.id:<8}{doctor.name[:21]:<22}{doctor.specialty[:21]:<22}"
                f"{doctor.phone[:15]:<16}{doctor.consultation_fee:.2f}"
            )

    def add_doctor(self) -> None:
        pin = read_required("Admin PIN: ")
        if pin != ADMIN_PIN:
            print("Access denied.")
            return

        doctor = Doctor(
            id=self.next_doctor_id(),
            name=read_required("Doctor name: "),
            specialty=read_required("Specialty: "),
            phone=read_required("Phone: "),
            consultation_fee=read_float("Consultation fee: "),
        )
        if doctor.consultation_fee <= 0:
            print("Consultation fee must be positive.")
            return
        self.doctors.append(doctor)
        self.save_doctors()
        print(f"Doctor added with ID {doctor.id}.")

    def schedule_appointment(self) -> None:
        if not self.patients:
            print("Register a patient before scheduling an appointment.")
            return
        if not self.doctors:
            print("Add a doctor before scheduling an appointment.")
            return

        self.show_patients(self.patients)
        patient_id = read_int("Patient ID: ")
        if not self.find_patient(patient_id):
            print("Patient not found.")
            return

        self.show_doctors()
        doctor_id = read_int("Doctor ID: ")
        if not self.find_doctor(doctor_id):
            print("Doctor not found.")
            return

        appointment = Appointment(
            id=self.next_appointment_id(),
            patient_id=patient_id,
            doctor_id=doctor_id,
            date=read_required("Date (YYYY-MM-DD): "),
            time=read_required("Time (HH:MM): "),
            status="SCHEDULED",
        )
        self.appointments.append(appointment)
        self.save_appointments()
        print(f"Appointment scheduled with ID {appointment.id}.")

    def show_appointments(self) -> None:
        if not self.appointments:
            print("No appointments found.")
            return
        print(f"{'ID':<8}{'Patient':<22}{'Doctor':<22}{'Date':<13}{'Time':<8}Status")
        print("-" * 92)
        for appointment in self.appointments:
            patient = self.find_patient(appointment.patient_id)
            doctor = self.find_doctor(appointment.doctor_id)
            print(
                f"{appointment.id:<8}{(patient.name if patient else 'Unknown')[:21]:<22}"
                f"{(doctor.name if doctor else 'Unknown')[:21]:<22}{appointment.date:<13}"
                f"{appointment.time:<8}{appointment.status}"
            )

    def update_appointment_status(self) -> None:
        self.show_appointments()
        if not self.appointments:
            return

        appointment_id = read_int("Appointment ID: ")
        appointment = next((item for item in self.appointments if item.id == appointment_id), None)
        if not appointment:
            print("Appointment not found.")
            return

        print("1. Completed")
        print("2. Cancelled")
        print("3. Scheduled")
        choice = read_int("Choose status: ")
        if choice == 1:
            appointment.status = "COMPLETED"
        elif choice == 2:
            appointment.status = "CANCELLED"
        elif choice == 3:
            appointment.status = "SCHEDULED"
        else:
            print("Invalid status.")
            return

        self.save_appointments()
        print("Appointment status updated.")

    def create_bill(self) -> None:
        if not self.patients:
            print("Register a patient before creating a bill.")
            return

        self.show_patients(self.patients)
        patient_id = read_int("Patient ID: ")
        if not self.find_patient(patient_id):
            print("Patient not found.")
            return

        bill = Bill(
            id=self.next_bill_id(),
            patient_id=patient_id,
            description=read_required("Description: "),
            amount=read_float("Amount: "),
            paid=False,
        )
        if bill.amount <= 0:
            print("Amount must be positive.")
            return
        self.bills.append(bill)
        self.save_bills()
        print(f"Bill created with ID {bill.id}.")

    def show_bills(self) -> None:
        if not self.bills:
            print("No bills found.")
            return
        print(f"{'ID':<8}{'Patient':<22}{'Description':<28}{'Amount':<12}Status")
        print("-" * 84)
        for bill in self.bills:
            patient = self.find_patient(bill.patient_id)
            print(
                f"{bill.id:<8}{(patient.name if patient else 'Unknown')[:21]:<22}"
                f"{bill.description[:27]:<28}{bill.amount:<12.2f}{'PAID' if bill.paid else 'UNPAID'}"
            )

    def mark_bill_paid(self) -> None:
        self.show_bills()
        if not self.bills:
            return

        bill_id = read_int("Bill ID: ")
        bill = next((item for item in self.bills if item.id == bill_id), None)
        if not bill:
            print("Bill not found.")
            return

        bill.paid = True
        self.save_bills()
        print("Bill marked as paid.")


def read_required(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Required.", end=" ")


def read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a valid number: ", end="")


def read_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Enter a valid amount: ", end="")


def main() -> None:
    app = HospitalManagementSystem()
    app.run()


if __name__ == "__main__":
    main()
