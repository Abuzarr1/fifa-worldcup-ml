"""
Team name standardization.

Different data sources name teams differently (e.g. "USA" vs "United States" vs
"United States of America"). Merging on these will silently drop rows if you don't
standardize first. Extend this map as you encounter mismatches in Sprint 1.

Usage:
    from src.team_names import standardize_team_name
    df["team"] = df["team"].apply(standardize_team_name)
"""

# Map: variant name -> canonical name
TEAM_NAME_MAP = {
    "United States": "USA",
    "United States of America": "USA",
    "US": "USA",
    "South Korea": "South Korea",
    "Korea Republic": "South Korea",
    "Ivory Coast": "Cote d'Ivoire",
    "Côte d'Ivoire": "Cote d'Ivoire",
    "DR Congo": "DR Congo",
    "Congo DR": "DR Congo",
    "Democratic Republic of the Congo": "DR Congo",
    "Cabo Verde": "Cape Verde",
    "IR Iran": "Iran",
    "Islamic Republic of Iran": "Iran",
    "Czechia": "Czech Republic",
}

# 2026 World Cup participating teams (48) — useful for validating your data covers
# every team you need before you start modeling. Fill in / confirm against the
# official FIFA squad list once all playoff spots are finalized.
WORLD_CUP_2026_TEAMS = [
    "USA", "Mexico", "Canada",  # hosts
    # UEFA (16)
    "Spain", "France", "England", "Portugal", "Germany", "Netherlands",
    "Belgium", "Croatia", "Switzerland", "Austria", "Scotland", "Norway",
    "Sweden", "Czech Republic", "Bosnia and Herzegovina",
    # CONMEBOL (6)
    "Argentina", "Brazil", "Uruguay", "Colombia", "Ecuador", "Paraguay",
    # CAF (9)
    "Morocco", "Senegal", "Egypt", "Algeria", "Ghana", "South Africa",
    "Cape Verde", "DR Congo", "Cote d'Ivoire",
    # AFC (8)
    "Japan", "South Korea", "Australia", "Iran", "Saudi Arabia",
    "Jordan", "Uzbekistan", "Qatar",
    # CONCACAF (extra, beyond hosts)
    "Panama", "Curacao", "Haiti",
    # OFC (1)
    "New Zealand",
    # Intercontinental playoff winners / remaining slots — confirm final list
    "Iraq",
]


def standardize_team_name(name: str) -> str:
    """Map a raw team name string to its canonical form."""
    if name is None:
        return name
    return TEAM_NAME_MAP.get(name.strip(), name.strip())
