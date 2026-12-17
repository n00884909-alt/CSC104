# =====================================================================
# Step 1: Specify the Loan Task
# =====================================================================
# Narrative:
# A borrower wants to know the monthly payment needed to repay a loan.
# Given the loan amount in dollars, the annual interest rate as a
# percentage, and the term in whole years, calculate and return the
# monthly payment. Use support functions to obtain the number of monthly
# periods and the monthly decimal interest rate. Let the calling code
# request the values and display the payment in dollars and cents.
#
# Nouns (Data):
# - borrower
# - monthly payment
# - loan amount (dollars)
# - annual interest rate (percentage)
# - term (whole years)
# - support functions
# - number of monthly periods
# - monthly decimal interest rate
# - calling code
# - dollars and cents
#
# Verbs (Actions):
# - wants, know, repay
# - calculate, return
# - use, obtain
# - request, display
#
# Structured English Plan:
# - Helpers:
#   - payment_periods(years): convert whole years to months (years * 12).
#   - monthly_interest_rate(annual_rate_percent): convert annual percent
#     to annual decimal (/ 100), then divide by 12 for monthly decimal rate.
# - Payment calculation:
#   - monthly_loan_payment(loan_amount, annual_rate_percent, years):
#     call payment_periods(years) -> n and
#     monthly_interest_rate(annual_rate_percent) -> r, then compute
#     P * r / (1 - (1 + r) ** (-n)) and return the unrounded result.
# - Input and display:
#   - Prompt the user for loan amount (float), annual rate percent (float),
#     and whole years (int), call monthly_loan_payment, and print the result
#     formatted to two decimal places.
#
# =====================================================================
# Step 2: Copilot Prompt & Review Notes
# =====================================================================
# Prompt model used:
# "Implement monthly_loan_payment from my docstring. Call the two existing
# helpers and store their results as n and r. Apply the supplied loan
# formula and return the unrounded payment. Do not add input, printing,
# conditions, or loops. Explain the order of the calls and when control
# returns to the caller."
#
# What I accepted/changed:
# - Kept payment_periods and monthly_interest_rate unchanged from Part A.
# - Used P * r / (1 - (1 + r) ** (-n)) returning an unrounded float, with
#   no input(), print(), if/else, or loops inside monthly_loan_payment.
#
# =====================================================================
# Step 3: Trace & Principal Scaling Explanation (First Case: $12,000, 6%, 5 yrs)
# =====================================================================
# Trace:
# 1. Input strings ("12000", "6", "5") are converted to float (12000.0,
#    6.0) and int (5) in the main block.
# 2. monthly_loan_payment(12000.0, 6.0, 5) is called; Python evaluates
#    payment_periods(5) -> 60 (stored in n) and
#    monthly_interest_rate(6.0) -> 0.005 (stored in r).
# 3. Each helper finishes and returns its value back to
#    monthly_loan_payment.
# 4. monthly_loan_payment computes 12000.0 * 0.005 / (1 - (1 + 0.005) ** (-60))
#    (~231.99375...) and returns that unrounded float to the caller.
# 5. The caller formats and prints the returned value as $231.99.
#
# Why doubling principal doubles the unrounded payment (fixed rate & term):
# In P * r / (1 - (1 + r) ** (-n)), r and n stay constant, so
# r / (1 - (1 + r) ** (-n)) is a constant multiplier. Multiplying P by 2
# multiplies the entire numerator (and thus the unrounded quotient) by 2.
# =====================================================================


def payment_periods(years):
    """Convert a loan term in whole years into monthly payment periods."""
    return years * 12


def monthly_interest_rate(annual_rate_percent):
    """Convert an annual percentage rate into a monthly decimal rate."""
    annual_decimal = annual_rate_percent / 100
    return annual_decimal / 12


def monthly_loan_payment(loan_amount, annual_rate_percent, years):
    """Calculate the unrounded monthly loan payment at month end.

    Inputs:
        loan_amount (float): Principal loan balance in dollars (positive).
        annual_rate_percent (float): Fixed nominal annual interest rate as a
            percentage (positive).
        years (int): Loan term in whole years (positive).

    Assumptions:
        Fixed nominal annual interest rate, monthly compounding, end-of-month
        payments, no fees.

    Returns:
        float: Unrounded monthly payment in dollars.
    """
    n = payment_periods(years)
    r = monthly_interest_rate(annual_rate_percent)
    return loan_amount * r / (1 - (1 + r) ** (-n))


if __name__ == "__main__":
    loan_amount = float(input("Enter loan amount in dollars: "))
    annual_rate_percent = float(input("Enter annual interest rate (%): "))
    years = int(input("Enter loan term in whole years: "))

    payment = monthly_loan_payment(loan_amount, annual_rate_percent, years)
    print(f"Monthly loan payment: ${payment:.2f}")