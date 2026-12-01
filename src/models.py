from dataclasses import dataclass


@dataclass
class Task:
    id: int
    titol: str
    assignatura: str
    estat: str = "pendent"

    def a_registre(self):
        return {
            "id": self.id,
            "titol": self.titol,
            "assignatura": self.assignatura,
            "estat": self.estat,
        }

    @classmethod
    def des_de_registre(cls, registre):
        return cls(
            id=registre["id"],
            titol=registre["titol"],
            assignatura=registre["assignatura"],
            estat=registre["estat"],
        )
