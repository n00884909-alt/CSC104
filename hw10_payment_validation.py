# =====================================================================
# Step 1: Specify Valid Input (Week 10 Validation Homework)
# =====================================================================
# Narrative:
# A user supplies a loan amount or savings goal, an annual interest rate
# as a percentage, and a term in years. Before calling a payment
# function, check that the amount and rate are positive and the years
# are positive and whole. When a value fails, display a clear message
# describing the first problem and skip that calculation. When all values
# pass, calculate and display the monthly amount.
#
# Nouns (Data):
# - user, loan amount, savings goal, annual interest rate (percentage)
# - term in years, payment function, monthly amount, error message
# - validators, helpers, loan section, savings section
#
# Verbs (Actions):
# - supplies, check, display, skip, calculate, convert, validate
#
# Structured English Plan:
# - Input conversion:
#   - Read amount/goal as float, annual interest rate as float, and years
#     as float (so fractional values like 2.5 are caught before int()).
# - Validation:
#   - Check is_positive_amount first, is_positive_rate second, and
#     is_valid_years third using an if/elif/else chain with `not`.
#   - If any check fails, print the first error message and skip the
#     calculation and its helpers.
# - Calculation:
#   - In the final `else` branch (all checks passed), convert years to
#     int (`int(years)`) and call monthly_loan_payment or
#     monthly_savings_payment (which call payment_periods and
#     monthly_interest_rate and return an unrounded float).
# - Display:
#   - Format and print the calculated monthly payment or monthly
#     savings deposit to two decimal places (`:.2f`).
#
# =====================================================================
# Step 2: Copilot Prompts, Review Notes & Required Explanations
# =====================================================================
# Prompt for is_positive_amount:
# "Implement is_positive_amount(amount) from its docstring using an
# if/else statement to return True if amount > 0 else False. Do not
# print, use input, loops, or exceptions."
#
# Prompt for is_positive_rate:
# "Implement is_positive_rate(annual_rate_percent) from its docstring
# using an if/else statement to return True if annual_rate_percent > 0
# else False. Do not print, use input, loops, or exceptions."
#
# Prompt for is_valid_years:
# "Implement is_valid_years from my header and docstring. Use
# if/elif/else to reject nonpositive years, then fractional years, and
# return True only when both requirements pass. Assume finite numeric
# input. Do not print, request input, use loops, or raise exceptions.
# Explain each path."
#
# Changes / review notes:
# - Kept payment_periods, monthly_interest_rate, monthly_loan_payment,
#   and monthly_savings_payment returning unrounded floats with no
#   input/print inside them.
# - Kept years as float during validation (checking `years % 1 != 0`)
#   and only converted `int(years)` inside the valid `else` branch so
#   inputs like 2.5 are not silently truncated to 2.
#
# Why 2.5 years fails is_valid_years:
# - 2.5 is positive (> 0), so it passes the nonpositive check, but
#   2.5 % 1 equals 0.5 (not 0), meaning it has a fractional part and is
#   not a whole number of years.
#
# Why `else` means "all checks passed" and why 0 years is unsafe:
# - Because the `if` checks `not is_positive_amount(...)`, `elif` checks
#   `not is_positive_rate(...)`, and `elif` checks `not is_valid_years(...)`
#   in order, reaching `else` guarantees every check returned True.
# - Passing 0 years makes n = 0; in the loan formula `1 - (1 + r) ** (-0)`
#   equals `1 - 1 = 0` (division by zero / ZeroDivisionError), and in the
#   savings formula `(1 + r) ** 0 - 1` equals `0` (also division by zero).
# =====================================================================


def payment_periods(years):
    """Convert a term in whole years into monthly compounding periods."""
    return years * 12


def monthly_interest_rate(annual_rate_percent):
    """Convert an annual percentage rate into a monthly decimal rate."""
    annual_decimal = annual_rate_percent / 100
    return annual_decimal / 12


def monthly_loan_payment(loan_amount, annual_rate_percent, years):
    """Calculate the unrounded monthly loan payment at month end."""
    n = payment_periods(years)
    r = monthly_interest_rate(annual_rate_percent)
    return loan_amount * r / (1 - (1 + r) ** (-n))


def monthly_savings_payment(savings_goal, annual_rate_percent, years):
    """Calculate the unrounded monthly deposit needed to reach a savings goal."""
    n = payment_periods(years)
    r = monthly_interest_rate(annual_rate_percent)
    return savings_goal * r / ((1 + r) ** n - 1)


def is_positive_amount(amount):
    """Return True if a numeric amount is greater than zero."""
    if amount > 0:
        return True
    else:
        return False


def is_positive_rate(annual_rate_percent):
    """Return True if a numeric annual percentage is above zero."""
    if annual_rate_percent > 0:
        return True
    else:
        return False


def is_valid_years(years):
    """Return True if numeric years are positive and whole."""
    if years <= 0:
        return False
    elif years % 1 != 0:
        return False
    else:
        return True


def run_direct_validator_tests():
    """Run all 10 direct validator tests without loops."""
    print("--- Direct Validator Tests ---")

    actual = is_positive_amount(12000)
    print(f"is_positive_amount(12000) -> expected: True, actual: {actual}")

    actual = is_positive_amount(0)
    print(f"is_positive_amount(0) -> expected: False, actual: {actual}")

    actual = is_positive_amount(-100)
    print(f"is_positive_amount(-100) -> expected: False, actual: {actual}")

    actual = is_positive_rate(6)
    print(f"is_positive_rate(6) -> expected: True, actual: {actual}")

    actual = is_positive_rate(0)
    print(f"is_positive_rate(0) -> expected: False, actual: {actual}")

    actual = is_positive_rate(-1)
    print(f"is_positive_rate(-1) -> expected: False, actual: {actual}")

    actual = is_valid_years(5)
    print(f"is_valid_years(5) -> expected: True, actual: {actual}")

    actual = is_valid_years(0)
    print(f"is_valid_years(0) -> expected: False, actual: {actual}")

    actual = is_valid_years(-2)
    print(f"is_valid_years(-2) -> expected: False, actual: {actual}")

    actual = is_valid_years(2.5)
    print(f"is_valid_years(2.5) -> expected: False, actual: {actual}")


if __name__ == "__main__":
    run_direct_validator_tests()

    print("\n--- Loan Payment Section ---")
    loan_amount = float(input("Enter loan amount in dollars: "))
    loan_rate = float(input("Enter annual interest rate (%): "))
    loan_years = float(input("Enter term in years: "))

    if not is_positive_amount(loan_amount):
        print("Error: Loan amount must be greater than zero.")
    elif not is_positive_rate(loan_rate):
        print("Error: Annual interest rate must be greater than zero.")
    elif not is_valid_years(loan_years):
        print("Error: Term in years must be a positive whole number.")
    else:
        whole_loan_years = int(loan_years)
        loan_payment = monthly_loan_payment(
            loan_amount, loan_rate, whole_loan_years
        )
        print(f"Monthly loan payment: ${loan_payment:.2f}")

    print("\n--- Savings Goal Section ---")
    savings_goal = float(input("Enter savings goal in dollars: "))
    savings_rate = float(input("Enter annual interest rate (%): "))
    savings_years = float(input("Enter term in years: "))

    if not is_positive_amount(savings_goal):
        print("Error: Savings goal must be greater than zero.")
    elif not is_positive_rate(savings_rate):
        print("Error: Annual interest rate must be greater than zero.")
    elif not is_valid_years(savings_years):
        print("Error: Term in years must be a positive whole number.")
    else:
        whole_savings_years = int(savings_years)
        savings_deposit = monthly_savings_payment(
            savings_goal, savings_rate, whole_savings_years
        )
        print(f"Monthly savings deposit: ${savings_deposit:.2f}")
