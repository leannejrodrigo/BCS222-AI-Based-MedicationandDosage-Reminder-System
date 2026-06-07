from pyswip import Prolog

prolog = Prolog()
prolog.consult("medicine.pl")

def patient_exists(name):
    query = f"patient({name}, _, _)"
    return bool(list(prolog.query(query)))

def add_patient(name, age, condition):
    try:
        prolog.assertz(f"patient({name}, {age}, {condition})")
        print(f"Patient '{name.title()}' added to Prolog.")
    except Exception as e:
        print(f"Error adding patient: {e}")

def add_medication(name, med_name, dose, unit, times, duration):
    try:
        prolog.assertz(f"medication({name}, {med_name}, {dose}, {unit}, {times}, {duration})")
        print(f" Medication for '{name.title()}' added to Prolog.")
    except Exception as e:
        print(f" Error adding medication: {e}")

def show_medication(name):
    query = f"medication({name}, MedName, Dose, Unit, Times, Duration)"
    results = list(prolog.query(query))

    if results:
        print(f"\n--- Medication Recommendation for {name.title()} ---")
        for med in results:
            print(f"Name: {med['MedName']}")
            print(f"Dose: {med['Dose']} {med['Unit']}")
            print(f"Frequency: {med['Times']} time(s) per {med['Duration']}")
            print(f"⏰ Reminder: Take {med['MedName']} - {med['Times']} time(s) per {med['Duration']}.")
    else:
        print(f"No medication found for {name.title()}.")

def main():
    print("==== AI Medication Reminder System ====\n")

    name = input("Enter patient's name (e.g., sidra): ").lower()

    if patient_exists(name):
        print(f"\nFound existing record for {name.title()}.")
    else:
        print(f"\n Patient '{name.title()}' not found in database.")
        age = input(f"Enter {name.title()}'s age: ")
        condition = input(f"Enter {name.title()}'s health condition (e.g., thyroid): ").lower()
        add_patient(name, age, condition)

        print(f"\n Enter medication details for {name.title()}:")
        med_name = input("Medication name (e.g., levothyroxine): ").lower()
        dose = input("Dose (e.g., 25): ")
        unit = input("Unit (e.g., mcg, mg): ").lower()
        times = input("How many times to take per period (e.g., 1): ")
        duration = input("Duration (e.g., day, week): ").lower()

        add_medication(name, med_name, dose, unit, times, duration)

    show_medication(name)

if __name__ == "__main__":
    main()

