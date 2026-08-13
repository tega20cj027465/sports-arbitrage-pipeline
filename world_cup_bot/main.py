import asyncio
from harmonizer import Harmonizer
from calculator import ArbCalculator
from stealth_manager import StealthManager
from config import TOTAL_BANKROLL, logging

logger = logging.getLogger("MainPipeline")

# Mock data simulating Agent 1 (Extraction) output
RAW_SCRAPED_DATA = [
    {"home": "Nigeria", "away": "Cote dIvoire", "bookmaker": "Bet9ja", "odds": [2.50, 3.20, 3.10]},
    {"home": "Super Eagles", "away": "Ivory Coast", "bookmaker": "SportyBet", "odds": [2.40, 3.50, 3.20]},
    {"home": "Nigeria", "away": "Ivory Coast", "bookmaker": "Pinnacle", "odds": [2.65, 3.10, 3.40]},
]

async def run_pipeline():
    harmonizer = Harmonizer()
    calculator = ArbCalculator()
    stealth = StealthManager()

    # 1. Harmonization Layer
    logger.info("Harmonizing data from multiple sources...")
    clean_markets = [harmonizer.standardize_market(data) for data in RAW_SCRAPED_DATA]

    # 2. Aggregation
    best_opportunity = calculator.find_best_odds(clean_markets)
    
    # 3. Calculation Layer
    logger.info(f"Analyzing {len(clean_markets)} market lines for Arbitrage...")
    result = calculator.calculate_stakes(best_opportunity["odds"], TOTAL_BANKROLL)

    if result["is_arb"]:
        logger.info(f"!!! ARBITRAGE FOUND !!!")
        logger.info(f"Profit: {result['profit_pct']:.2f}%")
        
        for outcome, stake in result["stakes"].items():
            bookie = best_opportunity["bookies"][outcome]
            odds = best_opportunity["odds"][outcome]
            print(f"Stake {stake:,.2f} NGN on [{outcome}] at {bookie} (Odds: {odds})")
        
        # 4. Stealth Execution (Simulated)
        # In a real scenario, you would trigger Playwright here to place bets.
        logger.info("Executing stealth execution sequences...")
    else:
        logger.info("No viable arbitrage detected. Triggering stealth mug-bet routine to maintain account health.")
        # Trigger mug bet if no arb is found to stay 'active'
        # await stealth.place_mug_bet(page, "Bet9ja")

if __name__ == "__main__":
    asyncio.run(run_pipeline())
