import csv
import sys

REQUIRED_HEADERS = [
    "employeeNo","emailAddress","initials","firstName","namePrefix","lastName",
    "gender","birthDate","startDate","deactivationDate","country","region","city",
    "zipCode","streetName","houseNo","houseNoSuffix","profileName","managerEmployeeNo",
    "departmentName","costCenterName","expenseGroupName"
]

REQUIRED_NON_EMPTY_FIELDS = [
    "employeeNo","emailAddress","initials","firstName","lastName","gender",
    "birthDate","country","city","zipCode","streetName","houseNo"
]

def check_import_csv(file_path):
    errors = []
    employee_numbers = set()

    try:
        with open(file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            try:
                headers = next(reader)
            except StopIteration:
                errors.append("❌ CSV bestand is leeg")
                return errors

            # Controleer exacte headers
            if set(headers) != set(REQUIRED_HEADERS):
                extra = set(headers) - set(REQUIRED_HEADERS)
                missing = set(REQUIRED_HEADERS) - set(headers)
                if extra:
                    errors.append(f"❌ Extra headers aanwezig: {extra}")
                if missing:
                    errors.append(f"❌ Ontbrekende headers: {missing}")
            else:
                print("✅ Headers correct")

            header_index = {header: idx for idx, header in enumerate(headers)}

            row_number = 1  # inclusief header
            for row in reader:
                row_number += 1

                # Controleer of alle komma's aanwezig zijn (aantal velden)
                if len(row) != len(headers):
                    errors.append(f"❌ Rij {row_number} heeft {len(row)} velden, verwacht {len(headers)}")
                    continue

                # Controleer verplichte velden niet leeg
                for field in REQUIRED_NON_EMPTY_FIELDS:
                    value = row[header_index[field]].strip()
                    if value == "":
                        errors.append(f"❌ Rij {row_number}: veld '{field}' mag niet leeg zijn")

                # Controleer unieke employeeNo
                employee_no = row[header_index["employeeNo"]].strip()
                if employee_no in employee_numbers:
                    errors.append(f"❌ Rij {row_number}: employeeNo '{employee_no}' is niet uniek")
                else:
                    employee_numbers.add(employee_no)

        if not errors:
            print("✅ CSV bestand is correct!")
        else:
            print("⚠️ Er zijn fouten gevonden:")
            for e in errors:
                print(e)

        return errors

    except FileNotFoundError:
        print(f"❌ Bestand '{file_path}' niet gevonden")
        return ["File not found"]

# Commandline interface
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Gebruik: python check_csv.py pad_naar_csv.csv")
    else:
        csv_path = sys.argv[1]
        check_import_csv(csv_path)
