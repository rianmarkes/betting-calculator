"""
Test script to verify betting calculations with specific examples.
"""
from betting_calculator import process_bet, calculate_bet_amount

# Example 1: Positive odds
book_odds_1 = 180  # +180 in American odds
fair_odds_1 = 165  # +165 in American odds
unit_size_1 = 1  # $1 per unit

# Example 2: Negative odds
book_odds_2 = -107  # -107 in American odds
fair_odds_2 = -118  # -118 in American odds
unit_size_2 = 1  # $1 per unit

# Process Example 1
print("EXAMPLE 1: Book odds +180, Fair odds +165")
print("-----------------------------------------")
result_1 = process_bet(book_odds_1, fair_odds_1)
bet_amount_1 = calculate_bet_amount(result_1["kelly_units"], unit_size_1)

print(f"Book odds: +{book_odds_1} (Decimal: {result_1['book_decimal_odds']:.2f})")
print(f"Fair odds: +{fair_odds_1} (Decimal: {result_1['fair_decimal_odds']:.2f})")
print(f"Book implied probability: {result_1['book_implied_probability']:.2f}%")
print(f"Fair implied probability: {result_1['fair_implied_probability']:.2f}%")
print(f"Expected Value: {result_1['expected_value']:.2f}%")
print(f"Kelly Criterion: {result_1['kelly_units']:.2f} units")
print(f"Recommended bet amount: ${bet_amount_1:.2f}")

# Process Example 2
print("\nEXAMPLE 2: Book odds -107, Fair odds -118")
print("-----------------------------------------")
result_2 = process_bet(book_odds_2, fair_odds_2)
bet_amount_2 = calculate_bet_amount(result_2["kelly_units"], unit_size_2)

print(f"Book odds: {book_odds_2} (Decimal: {result_2['book_decimal_odds']:.2f})")
print(f"Fair odds: {fair_odds_2} (Decimal: {result_2['fair_decimal_odds']:.2f})")
print(f"Book implied probability: {result_2['book_implied_probability']:.2f}%")
print(f"Fair implied probability: {result_2['fair_implied_probability']:.2f}%")
print(f"Expected Value: {result_2['expected_value']:.2f}%")
print(f"Kelly Criterion: {result_2['kelly_units']:.2f} units")
print(f"Recommended bet amount: ${bet_amount_2:.2f}")

# Expected values from your example
print("\nCOMPARISON WITH EXPECTED VALUES:")
print("Expected EV for Example 2: 4.82%")
print(f"Our calculated EV: {result_2['expected_value']:.2f}%")
print("Expected Kelly for Example 2: 1.29 units")
print(f"Our calculated Kelly: {result_2['kelly_units']:.2f} units")
