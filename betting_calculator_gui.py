"""
Betting Calculator GUI - A graphical interface for the betting calculator.

This application provides a user-friendly interface to calculate optimal bet sizes
based on book odds vs fair odds comparison. It also handles promotional bets like
no sweat bets and bonus/free bets.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from betting_calculator import process_bet, calculate_bet_amount, process_promo_bet

class BettingCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sports Betting Calculator")
        self.root.geometry("500x650")
        self.root.resizable(True, True)
        self.root.minsize(500, 650)  # Set minimum size
        
        # Set style
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("Arial", 12))
        self.style.configure("TButton", font=("Arial", 12))
        self.style.configure("TEntry", font=("Arial", 12))
        self.style.configure("Header.TLabel", font=("Arial", 14, "bold"))
        self.style.configure("Result.TLabel", font=("Arial", 12, "bold"))
        
        self.create_widgets()
        
    def create_widgets(self):
        # Create a canvas with scrollbar
        self.container = ttk.Frame(self.root)
        self.container.pack(fill=tk.BOTH, expand=True)
        
        # Make the container expandable
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        # Create canvas and scrollbar
        self.canvas = tk.Canvas(self.container)
        self.scrollbar = ttk.Scrollbar(self.container, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)
        
        # Configure the canvas
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        # Add mousewheel scrolling
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        
        # Create window inside canvas
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Grid the canvas and scrollbar
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.scrollbar.grid(row=0, column=1, sticky="ns")
        
        # Main frame
        main_frame = ttk.Frame(self.scrollable_frame, padding="20")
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
        
        # Promo section
        promo_frame = ttk.LabelFrame(main_frame, text="Promotional Bet Calculator", padding="10")
        promo_frame.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        
        # Bet type selection
        ttk.Label(promo_frame, text="Bet Type:").grid(row=0, column=0, sticky="w", pady=5)
        self.bet_type_var = tk.StringVar(value="standard")
        bet_type_frame = ttk.Frame(promo_frame)
        bet_type_frame.grid(row=0, column=1, sticky="w", pady=5)
        
        ttk.Radiobutton(bet_type_frame, text="Standard", variable=self.bet_type_var, value="standard").pack(side=tk.LEFT)
        ttk.Radiobutton(bet_type_frame, text="No Sweat", variable=self.bet_type_var, value="no_sweat").pack(side=tk.LEFT)
        ttk.Radiobutton(bet_type_frame, text="Bonus/Free", variable=self.bet_type_var, value="bonus").pack(side=tk.LEFT)
        
        # Bonus bet EV multiplier (for no sweat bets that convert to bonus bets)
        ttk.Label(promo_frame, text="Bonus Bet EV Multiplier (%):").grid(row=1, column=0, sticky="w", pady=5)
        self.bonus_ev_multiplier_var = tk.StringVar(value="50")
        self.bonus_ev_multiplier_entry = ttk.Entry(promo_frame, textvariable=self.bonus_ev_multiplier_var, width=15)
        self.bonus_ev_multiplier_entry.grid(row=1, column=1, sticky="w", pady=5)
        ttk.Label(promo_frame, text="(Expected value of bonus bet as % of face value)").grid(row=1, column=2, sticky="w", padx=(10, 0), pady=5)
        
        # Promo results section
        promo_results_frame = ttk.Frame(promo_frame)
        promo_results_frame.grid(row=2, column=0, columnspan=3, sticky="ew", pady=10)
        
        # Promo EV
        ttk.Label(promo_results_frame, text="Promo Expected Value:").grid(row=0, column=0, sticky="w", pady=5)
        self.promo_ev_var = tk.StringVar()
        ttk.Label(promo_results_frame, textvariable=self.promo_ev_var, style="Result.TLabel").grid(row=0, column=1, sticky="w", pady=5)
        
        # Optimal strategy
        ttk.Label(promo_results_frame, text="Optimal Strategy:").grid(row=1, column=0, sticky="w", pady=5)
        self.optimal_strategy_var = tk.StringVar()
        ttk.Label(promo_results_frame, textvariable=self.optimal_strategy_var, style="Result.TLabel").grid(row=1, column=1, sticky="w", pady=5)
        
        # Reset button
        reset_button = ttk.Button(main_frame, text="Reset", command=self.reset)
        reset_button.grid(row=5, column=0, columnspan=2, pady=10)
    
    def calculate(self):
        try:
            # Get input values
            book_odds_str = self.book_odds_var.get().strip()
            fair_odds_str = self.fair_odds_var.get().strip()
            unit_size_str = self.unit_size_var.get().strip()
            bet_type = self.bet_type_var.get()
            
            # Convert to appropriate types
            book_odds = int(book_odds_str)
            fair_odds = int(fair_odds_str)
            unit_size = float(unit_size_str)
            
            # Process the bet based on bet type
            if bet_type == "standard":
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
                
                # Clear promo fields
                self.promo_ev_var.set("")
                self.optimal_strategy_var.set("")
            else:
                # Handle promotional bets
                bonus_ev_multiplier_str = self.bonus_ev_multiplier_var.get().strip()
                bonus_ev_multiplier = float(bonus_ev_multiplier_str) / 100  # Convert from percentage to decimal
                
                promo_result = process_promo_bet(book_odds, fair_odds, bet_type, bonus_ev_multiplier)
                bet_amount = calculate_bet_amount(promo_result["kelly_units"], unit_size)
                
                # Update standard result fields
                self.book_decimal_var.set(f"{promo_result['book_decimal_odds']:.2f}")
                self.fair_decimal_var.set(f"{promo_result['fair_decimal_odds']:.2f}")
                self.book_prob_var.set(f"{promo_result['book_implied_probability']:.2f}%")
                self.fair_prob_var.set(f"{promo_result['fair_implied_probability']:.2f}%")
                self.ev_var.set(f"{promo_result['expected_value']:.2f}%")
                self.kelly_var.set(f"{promo_result['kelly_units']:.2f} units")
                self.bet_amount_var.set(f"${bet_amount:.2f}")
                
                # Update promo-specific fields
                self.promo_ev_var.set(f"{promo_result['expected_value']:.2f}%")
                self.optimal_strategy_var.set(promo_result['optimal_strategy'])
            
        except ValueError as e:
            messagebox.showerror("Input Error", "Please enter valid numbers for all fields.\n\nBook and Fair odds should be American odds (e.g., +180 or -110).\nUnit size should be a number (e.g., 100).\nBonus Bet EV Multiplier should be a percentage (e.g., 50).")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def reset(self):
        # Clear input fields
        self.book_odds_var.set("")
        self.fair_odds_var.set("")
        self.unit_size_var.set("100")
        self.bet_type_var.set("standard")
        self.bonus_ev_multiplier_var.set("50")
        
        # Clear result fields
        self.book_decimal_var.set("")
        self.fair_decimal_var.set("")
        self.book_prob_var.set("")
        self.fair_prob_var.set("")
        self.ev_var.set("")
        self.kelly_var.set("")
        self.bet_amount_var.set("")
        self.promo_ev_var.set("")
        self.optimal_strategy_var.set("")

    def _on_mousewheel(self, event):
        """Handle mousewheel scrolling"""
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

if __name__ == "__main__":
    root = tk.Tk()
    app = BettingCalculatorApp(root)
    root.mainloop()
