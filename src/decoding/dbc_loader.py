from pathlib import Path
import cantools


def load_dbc_file(dbc_path: Path):
    """
    Charge le fichier DBC et retourne l'objet base de données cantools.
    Le mode strict=False permet d'accepter certains chevauchements
    présents dans des DBC réels.
    """
    if not dbc_path.exists():
        raise FileNotFoundError(f"Fichier DBC introuvable : {dbc_path}")

    db = cantools.database.load_file(str(dbc_path), strict=False)
    return db