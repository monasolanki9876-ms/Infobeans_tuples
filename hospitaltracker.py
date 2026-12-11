'''
A hospital stores patient records for daily monitoring.

Fields:
patient_id, patient_name, age, disease

Requirements:
1. Read N patient records from the user and store them in a list of NamedTuples.
---
2. Display all patient details.
---
3. Display patients whose age is above 60 years.
---
4. Search for a patient using Patient ID.
---
5. Count the number of patients suffering from a particular disease.
---

Test Case:

Input:
Enter number of patients: 4

P101 Rajesh 65 Diabetes
P102 Suman 45 Fever
P103 Mohan 70 Diabetes
P104 Rita 35 Cold

Enter Patient ID: P103
Enter Disease: Diabetes

Expected Output:
Patient Found:
P103 Mohan 70 Diabetes

Patients Above 60:
P101 Rajesh 65 Diabetes
P103 Mohan 70 Diabetes

Patients with Diabetes:
2
'''


from collections import namedtuple

Patient = namedtuple("Patient", ["patient_id", "patient_name", "age", "disease"])

patients = []

n = int(input("Enter number of patients: "))

for i in range(n):
    data = input().split()
    patient_id = data[0]
    patient_name = data[1]
    age = int(data[2])
    disease = data[3]

    patients.append(Patient(patient_id, patient_name, age, disease))

print("\nAll Patient Details:")
for p in patients:
    print(p.patient_id, p.patient_name, p.age, p.disease)

patient_id = input("\nEnter Patient ID: ")
disease = input("Enter Disease: ")

print("\nPatient Found:")
found = False

for p in patients:
    if p.patient_id == patient_id:
        print(p.patient_id, p.patient_name, p.age, p.disease)
        found = True
        break

if not found:
    print("Patient Not Found")

print("\nPatients Above 60:")
for p in patients:
    if p.age > 60:
        print(p.patient_id, p.patient_name, p.age, p.disease)

count = 0

for p in patients:
    if p.disease.lower() == disease.lower():
        count += 1

print("\nPatients with", disease + ":", count)