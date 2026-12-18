"""
CSC104 - Programming Project 1: Two Payment Program Extensions
File: project1_payments.py
Selected Options:
  - Option 2: Payment amount check (message-result / classification)
  - Option 5: Late payment fee (numeric-result / calculation)

==============================================================================
OPTION 2: PAYMENT AMOUNT CHECK
==============================================================================
Narrative:
  Compare the amount a user actually paid with the required monthly payment.
  Return a clear message reporting whether there is a shortage, an exact
  payment, or an extra amount paid, including the dollar difference.

Inputs & Units:
  - required_payment (float): required monthly payment in dollars (> 0)
  - amount_paid (float): amount actually paid in dollars (>= 0)

Actions / Structured English:
  1. Validate required_payment > 0 and amount_paid >= 0.
     - If invalid, return a descriptive error message and skip comparison.
  2. Compare amount_paid to required_payment:
     - IF amount_paid < required_payment:
         shortage = required_payment - amount_paid
         return message with shortage amount
     - ELIF amount_paid == required_payment:
         return exact payment message
     - ELSE:
         extra = amount_paid - required_payment
         return message with extra amount

Actual Copilot Prompt (replace with your own if you generated code differently):
  "Write a Python function check_payment_amount(required_payment, amount_paid)
   that validates required_payment > 0 and amount_paid >= 0, uses if/elif/else
   to compare them, and returns a message reporting shortage, exact payment,
   or extra amount formatted to 2 decimal places."

==============================================================================
OPTION 5: LATE PAYMENT FEE
==============================================================================
Narrative:
  Calculate the total amount due based on the required monthly payment and
  the number of whole days late using classroom fee rules:
    - 0 days late: $0 fee
    - 1 to 5 days late: $10 fee
    - more than 5 days late: $25 fee

Inputs & Units:
  - required_payment (float): required monthly payment in dollars (> 0)
  - days_late (int): whole number of days past the due date (>= 0)

Actions / Structured English:
  1. Validate required_payment > 0 and days_late is a whole number >= 0.
     - If invalid, calling code displays an error message and skips calculation.
  2. Determine fee:
     - IF days_late == 0:
         fee = 0
     - ELIF days_late <= 5:
         fee = 10
     - ELSE:
         fee = 25
  3. Return required_payment + fee.

Actual Copilot Prompt (replace with your own if you generated code differently):
  "Write a Python function calculate_late_total(required_payment, days_late)
   that assumes validated inputs, uses if/elif/else to add $0 for 0 days,
   $10 for 1-5 days, or $25 for >5 days, and returns the numeric total due."
"""


# ==============================================================================
# VALIDATION HELPERS
# ==============================================================================

def is_positive_number(value):
    """Return True if value is a positive int or float (excluding bool)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0


def is_nonnegative_number(value):
    """Return True if value is a nonnegative int or float (excluding bool)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0


def is_nonnegative_whole(value):
    """Return True if value is a nonnegative whole number (int, excluding bool)."""
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


# ==============================================================================
# OPTION 2: PAYMENT AMOUNT CHECK
# ==============================================================================

def check_payment_amount(required_payment, amount_paid):
    """Compare amount_paid against required_payment and return a status message.

    Parameters:
        required_payment (int | float): Required monthly payment in dollars (> 0).
        amount_paid (int | float): Actual amount paid in dollars (>= 0).

    Returns:
        str: A message describing a shortage, exact payment, or extra amount,
             or a validation error message if inputs are invalid.

    Boundary Rules:
        - amount_paid < required_payment  -> shortage
        - amount_paid == required_payment -> exact payment
        - amount_paid > required_payment  -> extra amount
    """
    if not is_positive_number(required_payment):
        return "Invalid input: required payment must be greater than $0."
    if not is_nonnegative_number(amount_paid):
        return "Invalid input: amount paid cannot be negative."

    if amount_paid < required_payment:
        shortage = required_payment - amount_paid
        return f"Shortage of ${shortage:.2f}"
    elif amount_paid == required_payment:
        return "Exact payment"
    else:
        extra = amount_paid - required_payment
        return f"Extra amount of ${extra:.2f}"


# ==============================================================================
# OPTION 5: LATE PAYMENT FEE
# ==============================================================================

def calculate_late_total(required_payment, days_late):
    """Calculate the total amount due including any classroom late fee.

    Parameters:
        required_payment (int | float): Required monthly payment in dollars (> 0).
        days_late (int): Whole number of days late (>= 0).

    Returns:
        float: Total amount due (required_payment + fee).

    Boundary Rules:
        - days_late == 0    -> $0 fee
        - 1 <= days_late <= 5 -> $10 fee
        - days_late > 5     -> $25 fee
    """
    if days_late == 0:
        fee = 0
    elif days_late <= 5:
        fee = 10
    else:
        fee = 25

    return float(required_payment + fee)


def run_late_fee_option(required_payment, days_late):
    """Validate inputs before calling calculate_late_total and format output.

    Keeps validation error messages separate from numeric return values.
    """
    if not is_positive_number(required_payment):
        return "Invalid input: required payment must be greater than $0."
    if not is_nonnegative_whole(days_late):
        return "Invalid input: days late must be a nonnegative whole number."

    total = calculate_late_total(required_payment, days_late)
    return f"Total due: ${total:.2f}"


# ==============================================================================
# TEST SUITE & VERIFICATION
# ==============================================================================

def run_tests():
    """Run all boundary, valid, and invalid tests for both options."""
    print("=== OPTION 2: PAYMENT AMOUNT CHECK TESTS ===")
    opt2_tests = [
        ("Shortage (200 vs 250)", 250, 200, "Shortage of $50.00"),
        ("Exact (250 vs 250)", 250, 250, "Exact payment"),
        ("Extra (300 vs 250)", 250, 300, "Extra amount of $50.00"),
        ("Invalid paid (-1)", 250, -1, "Invalid input: amount paid cannot be negative."),
        ("Invalid required (0)", 0, 100, "Invalid input: required payment must be greater than $0."),
    ]
    for label, req, paid, expected in opt2_tests:
        actual = check_payment_amount(req, paid)
        print(f"{label} -> Expected: {expected} | Actual: {actual}")

    print("\n=== OPTION 5: LATE PAYMENT FEE TESTS ===")
    opt5_tests = [
        ("On time (0 days)", 250, 0, "Total due: $250.00"),
        ("Lower boundary (1 day)", 250, 1, "Total due: $260.00"),
        ("Upper boundary (5 days)", 250, 5, "Total due: $260.00"),
        ("Over 5 days (6 days)", 250, 6, "Total due: $275.00"),
        ("Invalid negative days (-1)", 250, -1, "Invalid input: days late must be a nonnegative whole number."),
        ("Invalid fractional days (2.5)", 250, 2.5, "Invalid input: days late must be a nonnegative whole number."),
        ("Invalid payment (0)", 0, 3, "Invalid input: required payment must be greater than $0."),
    ]
    for label, req, days, expected in opt5_tests:
        actual = run_late_fee_option(req, days)
        print(f"{label} -> Expected: {expected} | Actual: {actual}")


if __name__ == "__main__":
    run_tests()


# ==============================================================================
# EXPECTED-VS-ACTUAL TEST NOTES & EXPLANATIONS
# ==============================================================================
# Option 2 (Payment amount check):
#   - required=250, paid=200 -> amount_paid < required_payment is True, so it
#     selects the shortage branch and reports $50.00 shortage.
#   - required=250, paid=250 -> first condition is False; elif == is True, so
#     it reports "Exact payment".
#   - required=250, paid=300 -> both if and elif are False; default else runs
#     and reports $50.00 extra.
#   - required=250, paid=-1  -> caught by is_nonnegative_number validation.
#   - required=0,   paid=100 -> caught by is_positive_number validation.
#
# Option 5 (Late payment fee):
#   - required=250, days=0   -> days_late == 0 is True, fee=0, returns 250.0.
#   - required=250, days=1   -> == 0 is False; <= 5 is True, fee=10, returns 260.0.
#   - required=250, days=5   -> <= 5 is True (inclusive boundary), fee=10, returns 260.0.
#   - required=250, days=6   -> both if and elif are False; default else sets fee=25, returns 275.0.
#   - required=250, days=-1  -> rejected by is_nonnegative_whole (negative).
#   - required=250, days=2.5 -> rejected by is_nonnegative_whole (float, not int).
#   - required=0,   days=3   -> rejected by is_positive_number.