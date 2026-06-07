# 💊 AI-based Medication & Dosage Reminder System

An AI-powered medication reminder system that combines **Prolog** (logic programming) with **Python** (procedural/functional programming) to manage and display personalized medication schedules for patients.

> Built as a BCS222 – Programming Paradigms project at Canadian University Dubai.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Example Output](#example-output)
- [Limitations & Future Work](#limitations--future-work)

---

## Overview

This system is designed to assist elderly patients in managing their medication schedules. It allows users to look up existing patients in a Prolog knowledge base, or add new patients with their medication details. The system then displays a personalized medication reminder.

It demonstrates three programming paradigms in one project:
- **Logical** — Prolog handles all reasoning about patient-medication rules
- **Procedural** — Python orchestrates the step-by-step application flow
- **Functional** — Python functions are grouped and reusable with no shared mutable state

---

## Features

- 🔍 Look up existing patients by name
- ➕ Add new patients and their medication dynamically
- 💾 Persist new data to the `.pl` file so it survives restarts
- 📋 Display medication name, dose, unit, and frequency
- ⏰ Print a clear reminder message for each medication
- 🧠 Prolog-based inference for medication recommendations

---

## Tech Stack

| Layer | Technology |
|---|---|
| Logic / Knowledge Base | Prolog (SWI-Prolog) |
| Application / Interface | Python 3 |
| Prolog ↔ Python Bridge | `pyswip` library |

---

## Project Structure

```
medication-reminder-prolog-python/
│
├── medicine.pl        # Prolog knowledge base (patient facts + medication rules)
├── try.py             # Main Python application
└── README.md
```

---

## Setup & Installation

### Prerequisites

- Python 3.x
- SWI-Prolog installed on your machine
  - Download from: https://www.swi-prolog.org/Download.html
- `pyswip` Python library

### Install pyswip

```bash
pip install pyswip
```

### Clone the repository

```bash
git clone https://github.com/leannejrodrigo/medication-reminder-prolog-python.git
cd medication-reminder-prolog-python
```

> Make sure `medicine.pl` and `try.py` are in the **same directory** before running.

---

## Usage

Run the Python script from your terminal:

```bash
python try.py
```

You will be prompted to enter a patient's name. The system will either:
- **Find** the existing record and display their medication, or
- **Prompt you to add** a new patient with age, condition, and medication details

---

## How It Works

### Prolog Knowledge Base (`medicine.pl`)

The knowledge base stores:
- **Facts** about patients: `patient(Name, Age, Condition)`
- **Rules** that infer medication: `medication(X, MedName, Dose, Unit, Times, Duration) :- patient(X, Age, Condition)`

Both predicates are declared as `dynamic`, allowing new facts to be asserted at runtime.

**Conditions and medications covered:**

| Condition | Medication | Dose |
|---|---|---|
| Hypothyroidism (age 50) | Levothyroxine | 25 mcg/day |
| Hypothyroidism (age 60) | Levothyroxine | 50 mcg/day |
| Type 2 Diabetes | Metformin | 500 mg, 2×/day |
| Hypertension | Amlodipine Besylate | 5 mg/day |
| Ulcer | Omeprazole | 20 mg/day |
| Cholesterol | Simvastatin | 10 mg/day |

### Python Application (`try.py`)

| Function | Purpose |
|---|---|
| `patient_exists(name)` | Queries Prolog to check if patient is in the knowledge base |
| `add_patient(name, age, condition)` | Asserts a new patient fact into Prolog and appends to `.pl` file |
| `add_medication(...)` | Asserts a new medication fact and saves to file |
| `show_medication(name)` | Queries Prolog for the patient's medication and prints results |
| `main()` | Orchestrates the full user interaction flow |

---

## Example Output

**Existing patient:**
```
==== AI Medication Reminder System ====

Enter patient's name (e.g., sidra): john

Found existing record for John.

--- Medication Recommendation for John ---
Name: levothyroxine
Dose: 25 mcg
Frequency: 1 time(s) per day
Reminder: Take levothyroxine - 1 time(s) per day.
```

**New patient:**
```
==== AI Medication Reminder System ====

Enter patient's name (e.g., sidra): noura

Patient 'Noura' not found in database.
Enter Noura's age: 54
Enter Noura's health condition (e.g., thyroid): cholesterol
Patient 'Noura' added to Prolog.

Enter medication details for Noura:
Medication name (e.g., levothyroxine): simvastatin
Dose (e.g., 25): 50
Unit (e.g., mcg, mg): mg
How many times to take per period (e.g., 1): 2
Duration (e.g., day, week): day

--- Medication Recommendation for Noura ---
Name: simvastatin
Dose: 50 mg
Frequency: 2 time(s) per day
Reminder: Take simvastatin - 2 time(s) per day.
```

---

## Limitations & Future Work

**Current limitations:**
- No real-time push notifications; reminders are printed to the terminal only
- Medical facts and rules are hardcoded — expanding the knowledge base requires manual edits
- No input validation; invalid entries can cause the program to crash
- No GUI — runs entirely in the terminal

**Potential improvements:**
- Add a graphical or web-based interface
- Integrate a scheduler (e.g., `schedule` or `APScheduler`) for real timed reminders
- Expand the knowledge base with more conditions, drug interactions, and age ranges
- Add proper input validation and error handling throughout
- Support multiple medications per patient

---

## Authors

- Leanne Jessica Rodrigo
- Fasmin Nizar
- Sidra Sheikh
- Yasmin Akram Issa

**Course:** BCS222 – Programming Paradigms  
**Instructor:** Dr. Haythem El-Messiry  
**Institution:** Canadian University Dubai
