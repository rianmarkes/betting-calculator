"""
Betting Calculator GUI - A graphical interface for the betting calculator.

This application provides a user-friendly interface to calculate optimal bet sizes
based on book odds vs fair odds comparison.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from betting_calculator import process_bet, calculate_bet_amount

class BettingCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sports Betting Calculator")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Set style
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("Arial", 12))
        self.style.configure("TButton", font=("Arial", 12))
        self.style.configure("TEntry", font=("Arial", 12))
        self.style.configure("Header.TLabel", font=("Arial", 14, "bold"))
        self.style.configure("Result.TLabel", font=("Arial", 12, "bold"))
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Sports Betting Calculator", style="Header.TLabel")
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Input section
        input_frame = ttk.LabelFrame(main_frame, text="Bet Information", padding="10")
        input_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 20))
        
        # Book odds
        ttk.Label(input_frame, text="Book Odds (American):").grid(row=0, column=0, sticky="w", pady=5)
        self.book_odds_var = tk.StringVar()
        self.book_odds_entry = ttk.Entry(input_frame, textvariable=self.book_odds_var, width=15)
        self.book_odds_entry.grid(row=0, column=1, sticky="w", pady=5)
        ttk.Label(input_frame, text="(e.g., +180 or -110)").grid(row=0, column=2, sticky="w", padx=(10, 0), pady=5)
        
        # Fair odds
        ttk.Label(input_frame, text="Fair Odds (American):").grid(row=1, column=0, sticky="w", pady=5)
        self.fair_odds_var = tk.StringVar()
        self.fair_odds_entry = ttk.Entry(input_frame, textvariable=self.fair_odds_var, width=15)
        self.fair_odds_entry.grid(row=1, column=1, sticky="w", pady=5)
        ttk.Label(input_frame, text="(e.g., +165 or -120)").grid(row=1, column=2, sticky="w", padx=(10, 0), pady=5)
        
        # Unit size
        ttk.Label(input_frame, text="Unit Size ($):").grid(row=2, column=0, sticky="w", pady=5)
        self.unit_size_var = tk.StringVar(value="1")
        self.unit_size_entry = ttk.Entry(input_frame, textvariable=self.unit_size_var, width=15)
        self.unit_size_entry.grid(row=2, column=1, sticky="w", pady=5)
        
        # Calculate button
        calculate_button = ttk.Button(main_frame, text="Calculate", command=self.calculate)
        calculate_button.grid(row=2, column=0, columnspan=2, pady=10)
        
        # Results section
        results_frame = ttk.LabelFrame(main_frame, text="Results", padding="10")
        results_frame.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        
        # Book odds (decimal)
        ttk.Label(results_frame, text="Book Odds (Decimal):").grid(row=0, column=0, sticky="w", pady=5)
        self.book_decimal_var = tk.StringVar()
        ttk.Label(results_frame, textvariable=self.book_decimal_var, style="Result.TLabel").grid(row=0, column=1, sticky="w", pady=5)
        
        # Fair odds (decimal)
        ttk.Label(results_frame, text="Fair Odds (Decimal):").grid(row=1, column=0, sticky="w", pady=5)
        self.fair_decimal_var = tk.StringVar()
        ttk.Label(results_frame, textvariable=self.fair_decimal_var, style="Result.TLabel").grid(row=1, column=1, sticky="w", pady=5)
        
        # Book implied probability
        ttk.Label(results_frame, text="Book Implied Probability:").grid(row=2, column=0, sticky="w", pady=5)
        self.book_prob_var = tk.StringVar()
        ttk.Label(results_frame, textvariable=self.book_prob_var, style="Result.TLabel").grid(row=2, column=1, sticky="w", pady=5)
        
        # Fair implied probability
        ttk.Label(results_frame, text="Fair Implied Probability:").grid(row=3, column=0, sticky="w", pady=5)
        self.fair_prob_var = tk.StringVar()
        ttk.Label(results_frame, textvariable=self.fair_prob_var, style="Result.TLabel").grid(row=3, column=1, sticky="w", pady=5)
        
        # Expected value
        ttk.Label(results_frame, text="Expected Value:").grid(row=4, column=0, sticky="w", pady=5)
        self.ev_var = tk.StringVar()
        ttk.Label(results_frame, textvariable=self.ev_var, style="Result.TLabel").grid(row=4, column=1, sticky="w", pady=5)
        
        # Kelly criterion
        ttk.Label(results_frame, text="Kelly Criterion:").grid(row=5, column=0, sticky="w", pady=5)
        self.kelly_var = tk.StringVar()
        ttk.Label(results_frame, textvariable=self.kelly_var, style="Result.TLabel").grid(row=5, column=1, sticky="w", pady=5)
        
        # Recommended bet amount
        ttk.Label(results_frame, text="Recommended Bet Amount:").grid(row=6, column=0, sticky="w", pady=5)
        self.bet_amount_var = tk.StringVar()
        ttk.Label(results_frame, textvariable=self.bet_amount_var, style="Result.TLabel").grid(row=6, column=1, sticky="w", pady=5)
        
        # Promo section (placeholder for future implementation)
        promo_frame = ttk.LabelFrame(main_frame, text="Promo Handling (Coming Soon)", padding="10")
        promo_frame.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        
        ttk.Label(promo_frame, text="This section will allow you to factor in sportsbook promotions").grid(row=0, column=0, sticky="w", pady=5)
        
        # Reset button
        reset_button = ttk.Button(main_frame, text="Reset", command=self.reset)
        reset_button.grid(row=5, column=0, columnspan=2, pady=10)
    
    def calculate(self):
        try:
            # Get input values
            book_odds_str = self.book_odds_var.get().strip()
            fair_odds_str = self.fair_odds_var.get().strip()
            unit_size_str = self.unit_size_var.get().strip()
            
            # Convert to appropriate types
            book_odds = int(book_odds_str)
            fair_odds = int(fair_odds_str)
            unit_size = float(unit_size_str)
            
            # Process the bet
            result = process_bet(book_odds, fair_odds)
            bet_amount = calculate_bet_amount(result["kelly_units"], unit_size)
            
            # Update result fields
            self.book_decimal_var.set(f"{result['book_decimal_odds']:.2f}")
            self.fair_decimal_var.set(f"{result['fair_decimal_odds']:.2f}")
            self.book_prob_var.set(f"{result['book_implied_probability']:.2f}%")
            self.fair_prob_var.set(f"{result['fair_implied_probability']:.2f}%")
            self.ev_var.set(f"{result['expected_value']:.2f}%")
            self.kelly_var.set(f"{result['kelly_units']:.2f} units")
            self.bet_amount_var.set(f"${bet_amount:.2f}")
            
        except ValueError as e:
            messagebox.showerror("Input Error", "Please enter valid numbers for all fields.\n\nBook and Fair odds should be American odds (e.g., +180 or -110).\nUnit size should be a number (e.g., 100).")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def reset(self):
        # Clear input fields
        self.book_odds_var.set("")
        self.fair_odds_var.set("")
        self.unit_size_var.set("100")
        
        # Clear result fields
        self.book_decimal_var.set("")
        self.fair_decimal_var.set("")
        self.book_prob_var.set("")
        self.fair_prob_var.set("")
        self.ev_var.set("")
        self.kelly_var.set("")
        self.bet_amount_var.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = BettingCalculatorApp(root)
    root.mainloop()
