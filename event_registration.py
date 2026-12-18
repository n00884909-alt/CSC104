
"""
CSC104 - Term Project: Campus Event Registration (Student Choice A)
File: event_registration.py

==============================================================================
STRUCTURED ENGLISH / FLOW PLAN
==============================================================================
1. At startup, call load_registrations("registrations.csv"):
   - If the file does not exist -> start with an empty list [].
   - If the file exists and has only the header -> start with [].
   - If the file has a wrong header, missing fields, invalid values, or exceeds
     the 100-seat cumulative capacity -> display a clear error and exit
     WITHOUT overwriting the file.
2. Loop until user selects "5" (Save and quit):
   - Display menu (1–5) and read raw choice as string.
   - 1 (Add registration):
       * Prompt and validate nonblank single-line contact_name.
       * Prompt and validate ticket_category (student, employee, or guest).
       * Prompt and validate positive integer quantity.
       * Check quantity <= remaining seats (100 - tickets_sold).
       * If valid, append dict to registrations list; if rejected, change nothing.
   - 2 (Show registrations):
       * If empty, print an informative message.
       * Otherwise, print aligned columns: Name, Category, Quantity, Charge.
   - 3 (Show event summary):
       * Print registration count, tickets sold, seats remaining, and revenue.
   - 4 (Save data):
       * Write the full in-memory list to registrations.csv with one header.
       * If saving fails, display an error and keep running with data in memory.
   - 5 (Save and quit):
       * Call save_registrations(); only exit if the save succeeds.
   - Any other choice:
       * Explain that the choice is unknown and repeat the menu.

==============================================================================
DATA DICTIONARY & CSV LAYOUT
==============================================================================
File: registrations.csv (UTF-8, newline="", Python csv.DictReader/DictWriter)
Columns: contact_name, ticket_category, quantity
In-memory structure: list of dictionaries, each containing:
  - contact_name (str): nonblank single-line text (commas allowed)
  - ticket_category (str): "student" ($5.00), "employee" ($8.00), or "guest" ($12.00)
  - quantity (int): whole number > 0; cumulative sum <= 100
Calculated fields (never stored in CSV):
  - charge = TICKET_PRICES[ticket_category] * quantity
  - tickets_sold = sum of all quantities
  - seats_remaining = 100 - tickets_sold
  - total_revenue = sum of all charges

==============================================================================
MAIN COPILOT PROMPT (update if you used a different prompt)
==============================================================================
"Write a menu-driven Campus Event Registration program in Python using
 csv.DictReader and csv.DictWriter (UTF-8, newline=''), validating capacity
 of 100 seats, fixed ticket prices (student $5, employee $8, guest $12),
 refusing to overwrite malformed CSV files at startup, and ensuring Save and
 Quit only exits if the save succeeds."
"""

import csv
import os
import sys

DATA_FILE = "registrations.csv"
FIELDNAMES = ["contact_name", "ticket_category", "quantity"]
EVENT_CAPACITY = 100
TICKET_PRICES = {
    "student": 5.00,
    "employee": 8.00,
    "guest": 12.00,
}


# ==============================================================================
# CALCULATION HELPERS
# ==============================================================================

def calculate_charge(ticket_category, quantity):
    """Return the dollar charge for a single registration.

    Inputs: ticket_category (str in TICKET_PRICES), quantity (int > 0).
    Assumptions: Inputs are already validated.
    Returns: float charge. Side effects: None.
    """
    return TICKET_PRICES[ticket_category] * quantity


def calculate_summary(registrations):
    """Calculate total registrations, tickets sold, seats remaining, and revenue.

    Inputs: registrations (list[dict]).
    Returns: tuple (reg_count, tickets_sold, seats_remaining, revenue).
    Side effects: None.
    """
    reg_count = len(registrations)
    tickets_sold = sum(r["quantity"] for r in registrations)
    seats_remaining = EVENT_CAPACITY - tickets_sold
    revenue = sum(calculate_charge(r["ticket_category"], r["quantity"]) for r in registrations)
    return reg_count, tickets_sold, seats_remaining, revenue


# ==============================================================================
# CSV FILE LOAD & SAVE
# ==============================================================================

def load_registrations(filename=DATA_FILE):
    """Load registrations from CSV into a list of dicts, validating everything.

    Returns: list[dict] on success (empty list if file does not exist or is
             header-only).
    Failure behavior: Prints a clear error and exits the program without
             modifying or overwriting the invalid file.
    """
    if not os.path.exists(filename):
        return []

    registrations = []
    cumulative_tickets = 0

    try:
        with open(filename, mode="r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != FIELDNAMES:
                print(f"Error: Invalid CSV header in '{filename}'. Expected {FIELDNAMES}.")
                sys.exit(1)

            for row_num, row in enumerate(reader, start=2):
                if None in row or any(row.get(field) is None for field in FIELDNAMES):
                    print(f"Error: Malformed row {row_num} in '{filename}'. Startup aborted.")
                    sys.exit(1)

                name = row["contact_name"].strip()
                if not name or "\n" in name or "\r" in name:
                    print(f"Error: Invalid contact name on row {row_num} of '{filename}'.")
                    sys.exit(1)

                category = row["ticket_category"].strip().lower()
                if category not in TICKET_PRICES:
                    print(f"Error: Unknown ticket category '{category}' on row {row_num}.")
                    sys.exit(1)

                qty_text = row["quantity"].strip()
                if not qty_text.isdigit() or int(qty_text) <= 0:
                    print(f"Error: Invalid quantity '{qty_text}' on row {row_num}.")
                    sys.exit(1)

                quantity = int(qty_text)
                cumulative_tickets += quantity
                if cumulative_tickets > EVENT_CAPACITY:
                    print(f"Error: Cumulative tickets exceed capacity ({EVENT_CAPACITY}) at row {row_num}.")
                    sys.exit(1)

                registrations.append({
                    "contact_name": name,
                    "ticket_category": category,
                    "quantity": quantity,
                })

    except OSError as exc:
        print(f"Error reading '{filename}': {exc}")
        sys.exit(1)

    return registrations


def save_registrations(registrations, filename=DATA_FILE):
    """Write the complete in-memory registration list to CSV with one header.

    Returns: True if saved successfully, False if an error occurred.
    Side effects: Overwrites filename with current registrations.
    """
    try:
        with open(filename, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            for reg in registrations:
                writer.writerow({
                    "contact_name": reg["contact_name"],
                    "ticket_category": reg["ticket_category"],
                    "quantity": reg["quantity"],
                })
        return True
    except OSError as exc:
        print(f"Error: Could not save to '{filename}': {exc}")
        return False


# ==============================================================================
# INPUT VALIDATION & MENU ACTIONS
# ==============================================================================

def get_valid_name():
    """Prompt until a nonblank single-line contact name is entered."""
    name = input("Enter contact name: ").strip()
    while not name or "\n" in name or "\r" in name:
        print("Invalid input: contact name cannot be blank.")
        name = input("Enter contact name: ").strip()
    return name


def get_valid_category():
    """Prompt until student, employee, or guest is entered (case-insensitive)."""
    category = input("Enter ticket category (student/employee/guest): ").strip().lower()
    while category not in TICKET_PRICES:
        print("Invalid input: category must be student, employee, or guest.")
        category = input("Enter ticket category (student/employee/guest): ").strip().lower()
    return category


def get_valid_quantity():
    """Prompt until a positive whole-number integer is entered without crashing."""
    while True:
        raw = input("Enter ticket quantity: ").strip()
        if raw.isdigit() and int(raw) > 0:
            return int(raw)
        print("Invalid input: quantity must be a positive whole number.")


def add_registration(registrations):
    """Collect a validated booking and append it if capacity allows."""
    _, _, seats_remaining, _ = calculate_summary(registrations)
    if seats_remaining == 0:
        print("\nEvent is full (0 seats remaining). No more registrations accepted.")
        return

    name = get_valid_name()
    category = get_valid_category()
    quantity = get_valid_quantity()

    if quantity > seats_remaining:
        print(f"\nRejected: only {seats_remaining} seat(s) remaining. No record added.")
        return

    registrations.append({
        "contact_name": name,
        "ticket_category": category,
        "quantity": quantity,
    })
    charge = calculate_charge(category, quantity)
    print(f"\nRegistration added for {name}: {quantity} {category} ticket(s) (${charge:.2f}).")


def show_registrations(registrations):
    """Display all registrations in aligned columns, or an empty message."""
    if not registrations:
        print("\nNo registrations found.")
        return

    print(f"\n{'Contact Name':<25}{'Category':<12}{'Qty':>6}{'Charge':>12}")
    print("-" * 55)
    for reg in registrations:
        charge = calculate_charge(reg["ticket_category"], reg["quantity"])
        print(f"{reg['contact_name']:<25}{reg['ticket_category']:<12}{reg['quantity']:>6}{charge:>12.2f}")


def show_summary(registrations):
    """Display registration count, tickets sold, seats remaining, and revenue."""
    reg_count, tickets_sold, seats_remaining, revenue = calculate_summary(registrations)
    print("\n--- Event Summary ---")
    print(f"Registrations:   {reg_count}")
    print(f"Tickets sold:    {tickets_sold}")
    print(f"Seats remaining: {seats_remaining}")
    print(f"Total revenue:   ${revenue:.2f}")


def display_menu():
    """Print the required menu and return the user's raw choice."""
    print("\nCampus Event Registration")
    print("1. Add registration")
    print("2. Show registrations")
    print("3. Show event summary")
    print("4. Save data")
    print("5. Save and quit")
    return input("Enter choice (1-5): ").strip()


def main():
    """Load data, run the menu loop, and coordinate saving on exit."""
    registrations = load_registrations(DATA_FILE)

    while True:
        choice = display_menu()

        if choice == "1":
            add_registration(registrations)
        elif choice == "2":
            show_registrations(registrations)
        elif choice == "3":
            show_summary(registrations)
        elif choice == "4":
            if save_registrations(registrations, DATA_FILE):
                print(f"Data saved to '{DATA_FILE}'.")
        elif choice == "5":
            if save_registrations(registrations, DATA_FILE):
                print(f"Data saved to '{DATA_FILE}'. Goodbye!")
                break
            else:
                print("Save failed. Returning to menu so your data stays in memory.")
        else:
            print(f"Unknown choice '{choice}'. Please enter 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()