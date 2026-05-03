# Hospital Management System in Python

A clean, menu-driven Hospital Management System built with Python 3.

## Features

- Register and view patient records
- Search patients by name, phone number, or diagnosis
- View seeded doctors and add new doctors through an admin menu
- Schedule appointments between patients and doctors
- Update appointment status as scheduled, completed, or cancelled
- Create patient bills and mark bills as paid
- Persistent local storage in `data/` files
- Seed doctor data on first launch

## Run

```bash
python main.py
```

On some systems:

```bash
python3 main.py
```

## Admin

Default admin PIN:

```text
1234
```

Data is stored locally in:

- `data/patients.txt`
- `data/doctors.txt`
- `data/appointments.txt`
- `data/bills.txt`
