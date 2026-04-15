import yfinance as yf

def obtenir_cours_action(action_symbol: str) -> dict:
    """
    Récupère les informations financières réelles pour une action via Yahoo Finance.
    """
    try:
        if not action_symbol:
            return {"erreur": "Le symbole d'action ne peut être vide."}

        ticker = yf.Ticker(action_symbol)
        info = ticker.info

        # Validation de l'existence des données (yfinance renvoie un dict quasi-vide si symbole invalide)
        current_price = info.get('currentPrice') or info.get('regularMarketPrice')
        if not current_price:
            return {"erreur": f"Symbole invalide ou données de prix indisponibles pour {action_symbol}."}

        previous_close = info.get('previousClose') or info.get('regularMarketPreviousClose')
        volume = info.get('volume') or info.get('regularMarketVolume', "Non disponible")

        variation_jour = _calculer_variation(current_price, previous_close)

        return {
            "symbole": action_symbol,
            "prix_actuel": current_price,
            "variation_jour": variation_jour,
            "volume": volume
        }
    except Exception as e:
        return {"erreur": f"Impossible de récupérer les données pour {action_symbol}: {str(e)}"}

def _calculer_variation(current_price: float, previous_close: float) -> str:
    """
    Calcule la variation absolue et en pourcentage.
    """
    if not previous_close:
        return "Non calculable"
    
    change = current_price - previous_close
    change_percent = (change / previous_close) * 100
    return f"{change:+.2f} ({change_percent:+.2f}%)"
