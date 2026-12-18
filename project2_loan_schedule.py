"""
CSC104 - Project 2: Loan Repayment Schedule
File: project2_loan_schedule.py

==============================================================================
FLOW PLAN (STRUCTURED ENGLISH)
==============================================================================
1. Repeat until the user chooses "3" (Quit):
   a. Display menu:
        Loan Application
        1. Calculate monthly payment
        2. Display loan schedule
        3. Quit
   b. Read raw menu choice as string.
   c. IF choice == "1":
        - Prompt and validate fresh loan amount (>= $0.01 after rounding)
        - Prompt and validate fresh annual interest rate (> 0)
        - Prompt and validate fresh years (positive whole number -> int)
        - Calculate monthly payment using monthly_loan_payment()
        - Display formatted monthly payment
        - Return to menu
   d. ELIF choice == "2":
        - Prompt and validate fresh loan amount, annual interest rate, years
        - Build schedule with build_schedule(amount, rate, years)
        - IF schedule is empty:
            - Explain that the rounded payment cannot reduce the principal
        - ELSE:
            - Display headings, all aligned rows, total paid, and total interest
            - (Extra credit) Offer to save schedule to a new UTF-8 text file
        - Return to menu
   e. ELIF choice == "3":
        - Print goodbye message and exit loop cleanly
   f. ELSE:
        - Explain that the choice is unknown and prompt again

Actual Copilot Prompt (update if you used different prompts):
  "Complete build_schedule, format_schedule_row, display_schedule, and optional
   save_schedule for CSC104 Project 2 using Python round(val, 2) cent-rounding,
   storing each row in a dict inside a list, formatting columns to width 4 and
   width 12 with commas and 2 decimals, and handling FileExistsError on save."
"""


# ==============================================================================
# INPUT & CALCULATION HELPERS
# ==============================================================================

def get_menu_choice():
    """Display the Loan Application menu and return raw choice as a str."""
    print("\nLoan Application")
    print("1. Calculate monthly payment")
    print("2. Display loan schedule")
    print("3. Quit")
    return input("Enter choice (1-3): ").strip()


def get_positive_number(prompt):
    """Prompt until a positive finite float is entered; return float."""
    value = float(input(prompt))
    while value <= 0:
        print("Invalid input: value must be greater than 0.")
        value = float(input(prompt))
    return value


def get_valid_loan_amount():
    """Prompt until loan amount is >= $0.01 after rounding to cents."""
    amount = round(get_positive_number("Enter loan amount ($): "), 2)
    while amount < 0.01:
        print("Invalid input: loan amount must be at least $0.01 after rounding.")
        amount = round(get_positive_number("Enter loan amount ($): "), 2)
    return amount


def get_valid_years():
    """Retry until a positive whole number of years is entered; return int."""
    years = float(input("Enter loan term in years (whole number): "))
    while years <= 0 or years != int(years):
        print("Invalid input: years must be a positive whole number.")
        years = float(input("Enter loan term in years (whole number): "))
    return int(years)


def monthly_loan_payment(amount, annual_rate_percent, years):
    """Calculate unrounded monthly loan payment.

    Parameters:
        amount (float): Positive loan principal.
        annual_rate_percent (float): Positive annual interest rate (e.g., 6 for 6%).
        years (int): Positive integer number of years.

    Returns:
        float: Unrounded monthly payment. No input or output.
    """
    monthly_rate = annual_rate_percent / 100 / 12
    periods = years * 12
    return (amount * monthly_rate) / (1 - (1 + monthly_rate) ** (-periods))


# ==============================================================================
# NEW FUNCTIONS: SCHEDULE BUILDING, FORMATTING, DISPLAY, & EXTRA CREDIT SAVE
# ==============================================================================

def build_schedule(amount, annual_rate_percent, years):
    """Build a monthly loan repayment schedule using the cent-rounding policy.

    Parameters:
        amount (float): Loan amount >= $0.01.
        annual_rate_percent (float): Positive annual interest rate (e.g., 6 for 6%).
        years (int): Positive integer number of years.

    Returns:
        list[dict]: List of row dictionaries with keys:
            'number', 'beginning', 'payment', 'interest', 'principal', 'ending'.
            Returns [] if the rounded regular payment cannot reduce principal.
    """
    balance = round(amount, 2)
    monthly_rate = annual_rate_percent / 100 / 12
    periods = years * 12
    regular_payment = round(monthly_loan_payment(balance, annual_rate_percent, years), 2)

    # Check if regular payment can reduce first-month principal
    first_interest = round(balance * monthly_rate, 2)
    if regular_payment <= first_interest:
        return []

    rows = []
    number = 1

    while number <= periods and balance > 0:
        beginning = balance
        interest = round(beginning * monthly_rate, 2)
        amount_owed = round(beginning + interest, 2)

        if number == periods or regular_payment >= amount_owed:
            payment = amount_owed
        else:
            payment = regular_payment

        principal = round(payment - interest, 2)
        ending = round(beginning - principal, 2)

        row = {
            "number": number,
            "beginning": beginning,
            "payment": payment,
            "interest": interest,
            "principal": principal,
            "ending": ending,
        }
        rows.append(row)

        balance = ending
        number += 1

    return rows


def format_schedule_row(row):
    """Format one schedule row dictionary into an aligned string.

    Column widths:
        number: width 4
        beginning, payment, interest, principal, ending: width 12, commas, 2 decimals.

    Returns:
        str: One formatted line. Does not print.
    """
    return (
        f"{row['number']:>4}"
        f"{row['beginning']:>12,.2f}"
        f"{row['payment']:>12,.2f}"
        f"{row['interest']:>12,.2f}"
        f"{row['principal']:>12,.2f}"
        f"{row['ending']:>12,.2f}"
    )


def get_schedule_header():
    """Return the aligned column header line matching format_schedule_row()."""
    return (
        f"{'No.':>4}"
        f"{'Beginning':>12}"
        f"{'Payment':>12}"
        f"{'Interest':>12}"
        f"{'Principal':>12}"
        f"{'Ending':>12}"
    )


def display_schedule(rows):
    """Print headings, all schedule rows, total paid, and total interest.

    Parameters:
        rows (list[dict]): Nonempty list of row dictionaries from build_schedule().

    Returns:
        None. Does not modify rows.
    """
    header = get_schedule_header()
    print("\n" + header)
    print("-" * len(header))

    total_paid = 0.0
    total_interest = 0.0

    for row in rows:
        print(format_schedule_row(row))
        total_paid = round(total_paid + row["payment"], 2)
        total_interest = round(total_interest + row["interest"], 2)

    print("-" * len(header))
    print(f"Total paid:     ${total_paid:,.2f}")
    print(f"Total interest: ${total_interest:,.2f}")


def save_schedule(rows, filename):
    """Write valid nonempty rows to a new UTF-8 text file (Extra Credit).

    Return True on success. If the file exists, explain and return False
    without overwriting it.
    """
    try:
        with open(filename, "x", encoding="utf-8") as f:
            header = get_schedule_header()
            f.write(header + "\n")
            f.write("-" * len(header) + "\n")
            total_paid = 0.0
            total_interest = 0.0
            for row in rows:
                f.write(format_schedule_row(row) + "\n")
                total_paid = round(total_paid + row["payment"], 2)
                total_interest = round(total_interest + row["interest"], 2)
            f.write("-" * len(header) + "\n")
            f.write(f"Total paid:     ${total_paid:,.2f}\n")
            f.write(f"Total interest: ${total_interest:,.2f}\n")
        return True
    except FileExistsError:
        print(f"File '{filename}' already exists. Schedule was not overwritten.")
        return False


# ==============================================================================
# MAIN MENU LOOP
# ==============================================================================

def main():
    """Coordinate menu, fresh validated inputs, calculation, and display."""
    while True:
        choice = get_menu_choice()

        if choice == "1":
            amount = get_valid_loan_amount()
            rate = get_positive_number("Enter annual interest rate (%): ")
            years = get_valid_years()
            payment = monthly_loan_payment(amount, rate, years)
            print(f"\nMonthly payment: ${payment:,.2f}")

        elif choice == "2":
            amount = get_valid_loan_amount()
            rate = get_positive_number("Enter annual interest rate (%): ")
            years = get_valid_years()
            rows = build_schedule(amount, rate, years)

            if not rows:
                print("\nError: The rounded monthly payment cannot reduce the loan principal.")
            else:
                display_schedule(rows)
                save_choice = input("\nSave this schedule to a text file? (y/n): ").strip().lower()
                if save_choice == "y":
                    filename = input("Enter new filename (e.g., schedule.txt): ").strip()
                    if save_schedule(rows, filename):
                        print(f"Schedule saved to '{filename}'.")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print(f"Unknown choice '{choice}'. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()