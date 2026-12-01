from dataclasses import dataclass
from datetime import date


@dataclass
class Task:
    id: int
    titol: str
    assignatura: str
    estat: str = "pendent"
    data_limit: date | None = None

    def a_registre(self):
        registre = {
            "id": self.id,
            "titol": self.titol,
            "assignatura": self.assignatura,
            "estat": self.estat,
        }
        if self.data_limit is not None:
            registre["data_limit"] = self.data_limit.isoformat()
        return registre

    @classmethod
    def des_de_registre(cls, registre):
        data_limit = (
            date.fromisoformat(registre["data_limit"])
            if "data_limit" in registre
            else None
        )
        return cls(
            id=registre["id"],
            titol=registre["titol"],
            assignatura=registre["assignatura"],
            estat=registre["estat"],
            data_limit=data_limit,
        )
