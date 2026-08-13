import numpy as np
from config import MIN_ARB_MARGIN, MAX_ARB_MARGIN, logging

logger = logging.getLogger("MathEngine")

class ArbCalculator:
    @staticmethod
    def find_best_odds(market_list: list) -> dict:
        """Finds the maximum odds available for 1, X, and 2 across all books."""
        best_odds = {"1": 0, "X": 0, "2": 0}
        bookies = {"1": "", "X": "", "2": ""}

        for market in market_list:
            for outcome in ["1", "X", "2"]:
                if market["odds"][outcome] > best_odds[outcome]:
                    best_odds[outcome] = market["odds"][outcome]
                    bookies[outcome] = market["bookmaker"]
        
        return {"odds": best_odds, "bookies": bookies}

    @staticmethod
    def calculate_stakes(best_odds: dict, total_investment: float):
        """Calculates Arbitrage Margin and Stake Distribution."""
        try:
            o1, oX, o2 = best_odds["1"], best_odds["X"], best_odds["2"]
            
            # Implied Probabilities
            p1, pX, p2 = 1/o1, 1/oX, 1/o2
            arbitrage_margin = p1 + pX + p2
            
            # Check feasibility
            if arbitrage_margin < 1.0:
                profit_pct = (1 / arbitrage_margin) - 1
                
                # Check bounds
                if MIN_ARB_MARGIN <= profit_pct <= MAX_ARB_MARGIN:
                    stakes = {
                        "1": (total_investment * p1) / arbitrage_margin,
                        "X": (total_investment * pX) / arbitrage_margin,
                        "2": (total_investment * p2) / arbitrage_margin
                    }
                    return {
                        "is_arb": True,
                        "margin": arbitrage_margin,
                        "profit_pct": profit_pct * 100,
                        "stakes": stakes
                    }
            
            return {"is_arb": False}
        except ZeroDivisionError:
            logger.error("Odds array contained zero or invalid value.")
            return {"is_arb": False}
