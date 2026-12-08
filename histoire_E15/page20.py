def page20(gameState: dict) -> int:
    """Page 20 : Récompense de la prudence face à Draculora."""
    res: int = -2

    print("« Tant pis pour vous ! » feule-t-elle en s'enfuyant dans l'ombre.")
    print("Sur le guéridon, vous trouvez une gousse d'ail et une pomme (+1 PV).")
    if "ail" not in gameState["inventaire"]:
        gameState["inventaire"].append("ail")
    gameState["vie"] = gameState["vie"] + 1
    if gameState["vie"] > gameState["vie_max"]:
        gameState["vie"] = gameState["vie_max"]

    res = 21
    return res
