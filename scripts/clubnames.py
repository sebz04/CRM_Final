"""Short display names for clubs, shared by the network figures and the interactive page."""

SHORT = {"FC Barcelona": "Barcelona", "Real Madrid": "Real Madrid", "Bayern Munich": "Bayern",
         "Paris Saint-Germain": "PSG", "Manchester City": "Man City", "Liverpool FC": "Liverpool",
         "Juventus FC": "Juventus", "Chelsea FC": "Chelsea", "Atlético de Madrid": "Atlético",
         "Borussia Dortmund": "Dortmund", "Manchester United": "Man United", "Inter Milan": "Inter",
         "Arsenal FC": "Arsenal", "Tottenham Hotspur": "Tottenham", "SSC Napoli": "Napoli",
         "AC Milan": "Milan", "Bayer 04 Leverkusen": "Leverkusen", "AS Monaco": "Monaco",
         "RB Leipzig": "Leipzig", "Aston Villa": "Aston Villa", "Inter Miami CF": "Inter Miami",
         "Associazione Sportiva Roma": "Roma", "Real Betis Balompié": "Real Betis",
         "Ajax Amsterdam": "Ajax", "SL Benfica": "Benfica", "LOSC Lille": "Lille",
         "Stade Rennais": "Rennes", "Valencia CF": "Valencia", "ACF Fiorentina": "Fiorentina"}


def short(name):
    return SHORT.get(name, name.replace(" FC", "").replace("FC ", ""))
