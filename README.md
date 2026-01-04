# Sports Betting Calculator

A tool to calculate optimal bet sizes based on odds comparison between sportsbook odds and fair odds.

## Features

- Convert American odds to decimal odds
- Calculate implied probabilities
- Calculate expected value (EV) of bets
- Calculate optimal bet size using the Kelly Criterion
- Convert units to dollar amounts based on your unit size
- User-friendly graphical interface

## How to Use

1. Run the application:
   ```
   python betting_calculator_gui.py
   ```

2. Enter the required information:
   - **Book Odds**: The odds offered by the sportsbook (in American format, e.g., +180 or -110)
   - **Fair Odds**: The true odds of the event (in American format, e.g., +165 or -120)
   - **Unit Size**: The dollar amount of one unit (default: $100)

3. Click "Calculate" to see the results:
   - Book and Fair odds in decimal format
   - Implied probabilities
   - Expected Value (EV) of the bet
   - Kelly Criterion (optimal bet size in units)
   - Recommended bet amount in dollars

## Example

Input:
- Book Odds: +180
- Fair Odds: +165
- Unit Size: $100

Output:
- Book Odds (Decimal): 2.80
- Fair Odds (Decimal): 2.65
- Book Implied Probability: 35.71%
- Fair Implied Probability: 37.74%
- Expected Value: 5.61%
- Kelly Criterion: 0.78 units
- Recommended Bet Amount: $78.00

## Understanding the Results

- **Expected Value (EV)**: The percentage return you can expect on your bet in the long run. Positive EV bets are profitable over time.
- **Kelly Criterion**: A formula that determines the optimal size of a series of bets to maximize the logarithm of wealth. It helps balance risk and reward.

## Future Features

- Support for handling sportsbook promotions
- Bankroll management tools
- Historical tracking of bets and performance

## Requirements

- Python 3.6+
- Tkinter (included with most Python installations)

## License

This project is open source and available under the MIT License.
