# =============================================================================
# Step 1: Specify the Task
# =============================================================================
# Narrative:
# A borrower provides a loan term in whole years and an annual interest rate
# written as a percentage. Create one function that converts the years into
# the number of monthly payment periods. Create a second function that converts
# the annual percentage into a monthly decimal interest rate. Each function
# must return its result so another function can use it.
#
# Nouns (Data):
# - borrower
# - loan term (whole years)
# - annual interest rate (percentage)
# - number of monthly payment periods
# - monthly decimal interest rate
# - result
#
# Verbs (Actions):
# - provides
# - create
# - converts
# - return
# - use
#
# Structured English Plan:
# Function 1: payment_periods
# - Input data: loan term in whole years (positive integer)
# - Conversion: multiply years by 12 (months per year)
# - Returned result: total number of monthly payment periods (integer)
#
# Function 2: monthly_interest_rate
# - Input data: annual interest rate written as a percentage (e.g., 6 for 6%)
# - Conversion: divide the annual rate by 100 to get the annual decimal rate,
#   then divide that result by 12 to get the monthly decimal rate
# - Returned result: unrounded monthly decimal interest rate (float)
# =============================================================================


# =============================================================================
# Step 2: Document and Prompt (Copilot Notes)
# =============================================================================
# Actual Copilot Prompt 1 (for payment_periods):
# "Implement only payment_periods using its header and docstring. Use
# multiplication and return. Do not add input, print, validation, or loops.
# Explain how the argument becomes the parameter and how the answer returns
# to the caller."
#
# What I accepted/changed:
# Accepted `return years * 12`. Verified it contains no input(), print(),
# conditionals, or loops.
#
# Actual Copilot Prompt 2 (for monthly_interest_rate):
# "Implement only monthly_interest_rate using its header and docstring. First
# divide annual_rate_percent by 100 to convert the percentage to an annual
# decimal rate, then divide by 12 to get the monthly decimal rate. Return the
# unrounded numeric result. Do not add input, print, validation, or loops."
#
# What I accepted/changed:
# Accepted `annual_decimal = annual_rate_percent / 100` followed by
# `return annual_decimal / 12` (unrounded float). Verified no extra rounding
# or printing was added.
# =============================================================================


def payment_periods(years):
    """Convert a loan term from whole years into monthly payment periods.

    Input:
        years (int): Loan term in whole years (positive integer).
    Calculation:
        Multiply years by 12 months per year.
    Returns:
        int: Total number of monthly payment periods.
    Example:
        payment_periods(5) -> 60
    """
    return years * 12


def monthly_interest_rate(annual_rate_percent):
    """Convert an annual percentage interest rate into a monthly decimal rate.

    Input:
        annual_rate_percent (int or float): Annual interest rate written as a
            percentage (e.g., 6 represents 6%, not 0.06).
    Calculation:
        Divide annual_rate_percent by 100 to convert to an annual decimal rate,
        then divide by 12 to convert to a monthly decimal rate.
    Returns:
        float: Unrounded monthly interest rate as a decimal.
    Example:
        monthly_interest_rate(6) -> 0.005
    """
    annual_decimal = annual_rate_percent / 100
    return annual_decimal / 12


# =============================================================================
# Step 3: Verify the Helpers (Six Labeled Tests)
# =============================================================================
print("--- payment_periods tests ---")
print("1 year | expected: 12 | actual:", payment_periods(1))
print("5 years | expected: 60 | actual:", payment_periods(5))
print("10 years | expected: 120 | actual:", payment_periods(10))

print("\n--- monthly_interest_rate tests ---")
print("6 percent | expected: 0.005 | actual:", monthly_interest_rate(6))
print("12 percent | expected: 0.01 | actual:", monthly_interest_rate(12))
print("3 percent | expected: 0.0025 | actual:", monthly_interest_rate(3))


# =============================================================================
# Explain Your Understanding
# =============================================================================
# 1. Why is 0.005 the monthly rate for 6% annually?
#    A percentage means "per 100," so 6% as a decimal annual rate is
#    6 / 100 = 0.06. Because there are 12 months in a year, dividing the annual
#    decimal rate by 12 gives 0.06 / 12 = 0.005 per month.
#
# 2. What is the difference between a parameter and an argument in
#    payment_periods(5)?
#    `years` is the parameter—the variable name in the function definition
#    that receives the incoming value. `5` is the argument—the actual value
#    passed into the function when it is called. When payment_periods(5) runs,
#    the argument 5 is assigned to the parameter `years`.
#
# 3. Why must these helpers return rather than only print?
#    `print()` only displays text on the screen for a human to read and gives
#    nothing usable back to the program (None). `return` sends the computed
#    numeric value back to the caller so another function—such as the monthly
#    payment calculation in Part B—can store and use it in further math.
# =============================================================================
