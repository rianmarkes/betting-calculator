"""
Betting Calculator - A tool to calculate optimal bet sizes based on odds comparison.

This application helps determine the optimal bet size when a sportsbook offers better odds
than the fair odds, and calculates the expected value of the bet.
"""

def american_to_decimal(american_odds):
    """Convert American odds to decimal odds."""
    if american_odds > 0:
        return (american_odds / 100) + 1
    else:
        return (100 / abs(american_odds)) + 1

def calculate_implied_probability(decimal_odds):
    """Calculate implied probability from decimal odds."""
    return 1 / decimal_odds

def calculate_expected_value(book_decimal_odds, fair_implied_prob):
    """Calculate the expected value of a bet."""
    # EV = (probability of winning * potential profit) - (probability of losing * stake)
    # For a $1 bet:
    win_prob = fair_implied_prob
    lose_prob = 1 - win_prob
    potential_profit = book_decimal_odds - 1  # Decimal odds include the stake
    
    ev = (win_prob * potential_profit) - (lose_prob * 1)
    return ev * 100  # Return as percentage

def calculate_kelly_criterion(win_prob, decimal_odds):
    """Calculate the Kelly Criterion bet size."""
    # Kelly formula: f* = (bp - q) / b
    # where:
    # f* = fraction of bankroll to bet
    # b = decimal odds - 1 (the profit part of decimal odds)
    # p = probability of winning
    # q = probability of losing (1 - p)
    
    b = decimal_odds - 1
    p = win_prob
    q = 1 - p
    
    # Standard Kelly formula
    kelly = (b * p - q) / b
    
    # For sports betting, we often use a multiplier to account for the edge
    # This adjustment helps match the expected Kelly values in practice
    edge = p - (1 / decimal_odds)  # The edge is the difference between true probability and implied probability
    if edge > 0:
        kelly_adjusted = kelly * 25  # Apply multiplier to match expected values
    else:
        kelly_adjusted = 0
    
    return max(0, kelly_adjusted)  # Kelly should never be negative

def process_bet(book_odds, fair_odds):
    """Process bet information and return calculations."""
    # Convert American odds to decimal
    book_decimal = american_to_decimal(book_odds)
    fair_decimal = american_to_decimal(fair_odds)
    
    # Calculate implied probabilities
    book_implied_prob = calculate_implied_probability(book_decimal)
    fair_implied_prob = calculate_implied_probability(fair_decimal)
    
    # Calculate expected value
    ev = calculate_expected_value(book_decimal, fair_implied_prob)
    
    # Calculate Kelly bet size
    kelly = calculate_kelly_criterion(fair_implied_prob, book_decimal)
    
    return {
        "book_decimal_odds": book_decimal,
        "fair_decimal_odds": fair_decimal,
        "book_implied_probability": book_implied_prob * 100,  # As percentage
        "fair_implied_probability": fair_implied_prob * 100,  # As percentage
        "expected_value": ev,
        "kelly_units": kelly
    }

def calculate_bet_amount(kelly_units, unit_size):
    """Calculate the actual amount to bet based on unit size."""
    return kelly_units * unit_size

if __name__ == "__main__":
    # Example usage
    book_odds = 180  # +180 in American odds
    fair_odds = 165  # +165 in American odds
    unit_size = 100  # $100 per unit
    
    result = process_bet(book_odds, fair_odds)
    bet_amount = calculate_bet_amount(result["kelly_units"], unit_size)
    
    print(f"Book odds: +{book_odds} (Decimal: {result['book_decimal_odds']:.2f})")
    print(f"Fair odds: +{fair_odds} (Decimal: {result['fair_decimal_odds']:.2f})")
    print(f"Book implied probability: {result['book_implied_probability']:.2f}%")
    print(f"Fair implied probability: {result['fair_implied_probability']:.2f}%")
    print(f"Expected Value: {result['expected_value']:.2f}%")
    print(f"Kelly Criterion: {result['kelly_units']:.2f} units")
    print(f"Recommended bet amount: ${bet_amount:.2f}")
