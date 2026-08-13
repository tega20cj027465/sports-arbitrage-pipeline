from fuzzywuzzy import process
from config import TEAM_MAP, logging

logger = logging.getLogger("Harmonizer")

class Harmonizer:
    def __init__(self, target_names=None):
        self.standard_names = target_names or list(set(TEAM_MAP.values()))

    def resolve_team(self, raw_name: str) -> str:
        """Standardizes team names using exact mapping or fuzzy matching."""
        # 1. Check direct dictionary
        if raw_name in TEAM_MAP:
            return TEAM_MAP[raw_name]
        
        # 2. Fuzzy Match
        best_match, score = process.extractOne(raw_name, self.standard_names)
        
        if score > 85:
            return best_match
        
        logger.warning(f"Low confidence for match: {raw_name} -> {best_match} ({score})")
        return raw_name # Fallback to raw if match is poor

    def standardize_market(self, raw_data: dict) -> dict:
        """Clean raw extraction data into a unified schema."""
        return {
            "match_id": f"{self.resolve_team(raw_data['home'])} vs {self.resolve_team(raw_data['away'])}",
            "home_team": self.resolve_team(raw_data['home']),
            "away_team": self.resolve_team(raw_data['away']),
            "bookmaker": raw_data['bookmaker'],
            "odds": {
                "1": float(raw_data['odds'][0]),
                "X": float(raw_data['odds'][1]),
                "2": float(raw_data['odds'][2])
            }
        }
