# Persistant multi-BFG datastore
# PK -> SN + Nickname

import sqlite3

from bfg import BFG

class BFGStore:
    def __init__(self, db_path: str):
        self.db = sqlite3.connect(db_path)

        """
        Loads all BFGs from persistant storage

        Returns: dict[BFG ID, BFG class]    
        """
    def load_all(self) -> dict[int, BFG]:
        pass

    def save_all(self, bfgs: dict[int, BFG]) -> None:
        pass

        """
        Saves a BFG info to persistant storage

        Args: bfg (BFG) - a BFG object
        """
    def save(self, bfg: BFG) -> None:
        pass