"""
CSC104 - Week 12 Homework: Repeating Loan Menu
File: week12_loan_menu.py

==============================================================================
MENU PLAN (STRUCTURED ENGLISH)
==============================================================================
1. Repeat while choice != "3":
   a. Display the Loan Calculator menu (1, 2, 3) and read choice as text.
   b. IF choice == "1":
        - Prompt and validate loan amount (> 0) with a while loop.
        - Prompt and validate annual interest rate (> 0) with a while loop.
        - Prompt and validate years (> 0 and whole-valued) as float,
          then convert to int after validation.
        - Call monthly_loan_payment(amount, rate, years).
        - Display the monthly payment rounded to 2 decimal places.
   c. ELIF choice == "2":
        - Prompt and validate years (> 0 and whole-valued), convert to int.
        - Calculate number_of_payments = years * 12.
        - Use a for loop with range(1, number_of_payments + 1) to print
          "Payment 1" through "Payment N".
   d. ELIF choice == "3":
        - Display a goodbye message and stop the loop.
   e. ELSE:
        - Explain the choice is unknown and redisplay the menu.

Source / Copilot Note:
  Generated with assistance to implement the repeating while menu, input
  validation loops, and for/range() payment-label output. Reviewed against
  all Week 12 test cases.
"""


def get_menu_choice():
    """Display the Loan Calculator menu and return the user's raw choice as str."""
    print("\nLoan Calculator")
    print("1. Calculate a monthly loan payment")
    print("2. Display payment numbers for a loan term")
    print("3. Quit")
    return input("Enter choice (1-3): ").strip()


def get_positive_number(prompt):
    """Prompt until a positive float is entered; retry 0 or negative values."""
    value = float(input(prompt))
    while value <= 0:
        print("Invalid input: value must be greater than zero.")
        value = float(input(prompt))
    return value


def get_valid_years():
    """Prompt until a positive whole-number year value is entered; return int."""
    years = float(input("Enter loan term in years (whole number): "))
    while years <= 0 or years != int(years):
        print("Invalid input: years must be a positive whole number.")
        years = float(input("Enter loan term in years (whole number): "))
    return int(years)


def monthly_loan_payment(amount, annual_rate_percent, years):
    """Return the unrounded monthly loan payment.

    Inputs:
        amount (float): Positive loan amount.
        annual_rate_percent (float): Positive annual rate (e.g., 6 for 6%).
        years (int): Positive whole number of years.
    """
    monthly_rate = annual_rate_percent / 100 / 12
    periods = years * 12
    return (amount * monthly_rate) / (1 - (1 + monthly_rate) ** (-periods))


def main():
    """Run the repeating loan calculator menu until the user chooses '3'."""
    choice = ""
    while choice != "3":
        choice = get_menu_choice()

        if choice == "1":
            amount = get_positive_number("Enter loan amount ($): ")
            rate = get_positive_number("Enter annual interest rate (%): ")
            years = get_valid_years()
            payment = monthly_loan_payment(amount, rate, years)
            print(f"\nMonthly payment: ${payment:,.2f}")

        elif choice == "2":
            years = get_valid_years()
            number_of_payments = years * 12
            print()
            for payment_number in range(1, number_of_payments + 1):
                print(f"Payment {payment_number}")

        elif choice == "3":
            print("Goodbye!")

        else:
            print(f"Unknown choice '{choice}'. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()