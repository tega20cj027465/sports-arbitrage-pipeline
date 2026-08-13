import logging

# Logging Setup
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# Thresholds
MIN_ARB_MARGIN = 0.015  # 1.5% minimum profit
MAX_ARB_MARGIN = 0.080  # 8% (Anything higher is likely a "Palpable Error" by the bookie)
TOTAL_BANKROLL = 50000  # Total Investment in NGN

# Proxy Configuration (Local Nigerian Proxies)
PROXIES = {
    "http": "http://user:pass@ng-proxy.com:8080",
    "https": "http://user:pass@ng-proxy.com:8080"
}

# Standardized Team Mapping (FIFA Official Names)
TEAM_MAP = {
    "Ivory Coast": "Côte d'Ivoire",
    "Cote dIvoire": "Côte d'Ivoire",
    "Nigeria": "Nigeria",
    "Super Eagles": "Nigeria",
    "USA": "United States",
    "United States of America": "United States",
    "South Korea": "Korea Republic",
}

BOOKMAKERS = ["Bet9ja", "SportyBet", "BetKing", "Pinnacle"]
