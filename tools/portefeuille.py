import yfinance as yf

def calculer_valeur_portefeuille(portefeuille_str: str) -> dict:
    """
    Calcule la valeur totale et les variations d'un portefeuille formaté "SYMB:QTY|SYMB:QTY".
    """
    if not portefeuille_str:
        return {"erreur": "Format invalide. Utilisez le format SYMB:QTY|SYMB:QTY."}

    total_valeur_actuelle = 0.0
    total_valeur_precedente = 0.0
    details = {}
    
    try:
        items = portefeuille_str.split('|')
        
        for item in items:
            if ':' not in item:
                continue
            sym, qty_str = item.split(':', 1)
            sym = sym.strip().upper()
            try:
                qty = float(qty_str)
                if qty <= 0:
                    continue
            except ValueError:
                continue
                
            ticker = yf.Ticker(sym)
            info = ticker.info
            
            # Gestion défensive des prix
            current_price = info.get('currentPrice') or info.get('regularMarketPrice')
            previous_close = info.get('previousClose') or info.get('regularMarketPreviousClose')
            
            if not current_price:
                return {"erreur": f"Prix introuvable pour {sym}."}

            valeur_ligne = current_price * qty
            total_valeur_actuelle += valeur_ligne
            
            # Pour la variation globale du jour, on cumule les clôtures précédentes
            if previous_close:
                total_valeur_precedente += previous_close * qty
            
            details[sym] = {
                "quantite": qty,
                "prix_unitaire": current_price,
                "valeur_totale": f"{valeur_ligne:.2f}"
            }

        # Validation SRP: Calcul de la variation délégué ou encapsulé
        if total_valeur_precedente > 0:
            var_absolue = total_valeur_actuelle - total_valeur_precedente
            var_pourcentage = (var_absolue / total_valeur_precedente) * 100
            variation_globale = f"{var_absolue:+.2f} ({var_pourcentage:+.2f}%)"
        else:
            variation_globale = "Non applicable"

        return {
            "lignes_actions": details,
            "valeur_totale": f"{total_valeur_actuelle:.2f}",
            "variation_globale_jour": variation_globale
        }
    except Exception as e:
        return {"erreur": f"Impossible d'évaluer le portefeuille: {str(e)}"}
