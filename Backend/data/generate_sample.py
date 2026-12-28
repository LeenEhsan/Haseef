"""Create sample_records.xlsx. Every person, company and number is invented."""
import random
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook

random.seed(7)

DOCTORS = [("Salem Demo", "General Practice"), ("Huda Demo", "Internal Medicine"),
           ("Majed Demo", "Pediatrics"), ("Reem Demo", "Orthopedics")]
CONTRACTS = ["Sample Insurance One", "Sample Insurance Two", "Sample Insurance Three"]
CASES = [
    ("E11.9(Type 2 diabetes mellitus)", "Follow-up visit", [("D100", "Metformin 500 mg", 20), ("L200", "HbA1c test", 90)]),
    ("I10(Essential hypertension)", "Headache", [("D110", "Amlodipine 5 mg", 25), ("C300", "Consultation", 100)]),
    ("J02.9(Acute pharyngitis)", "Sore throat", [("D120", "Paracetamol 500 mg", 10), ("C300", "Consultation", 100)]),
    ("M54.5(Low back pain)", "Back pain", [("R400", "Lumbar spine MRI", 5200), ("D130", "Ibuprofen 400 mg", 15)]),
    ("K21.9(Reflux disease)", "Heartburn", [("D140", "Omeprazole 20 mg", 30), ("C300", "Consultation", 100)]),
]
HEADERS = ["Patient Name", "Contract", "INV NO.", "Treatment Date", "ICD10CODE", "SignificantSignes",
           "Chief Complaint", "CLAIM_TYPE", "REFER_IND", "EMER_IND", "Pay to", "ServiceCode",
           "ServiceDescription", "INCUR_DATE_FROM", "INCUR_DATE_TO", "QTY", "Item_Unit_Price",
           "Gross Amount", "Gross_AmountNoVat", "Vat Amount", "VAT Amount", "Discount", "Deductible",
           "Special Discount", "Net Amount", "Company", "Name", "Specialty"]

wb = Workbook()
ws = wb.active
ws.append(HEADERS)
for visit in range(1, 61):
    doctor, specialty = random.choice(DOCTORS)
    contract = random.choice(CONTRACTS)
    icd, complaint, services = random.choice(CASES)
    day = (date(2025, 1, 1) + timedelta(days=random.randrange(90))).isoformat()
    refer, emergency = random.choices("NY", [9, 1])[0], random.choices("NY", [9, 1])[0]
    patient = f"Sample Patient {random.randint(1, 20):02d}"
    for code, service, price in services:
        qty = random.choices([1, 2, 12], [8, 3, 1])[0] if code.startswith("D") else 1
        amount = price * qty
        vat = round(amount * 0.15, 2)
        discount = round(amount * random.choice([0, 0.1, 0.2]), 2)
        ws.append([patient, contract, f"DEMO-{visit:04d}", day, icd, "No significant signs", complaint,
                   "Outpatient", refer, emergency, "Provider", code, service, day, day, qty, price,
                   amount + vat, amount, vat, vat, discount, 0, 0, round(amount + vat - discount, 2),
                   contract, doctor, specialty])
wb.save(Path(__file__).with_name("sample_records.xlsx"))
