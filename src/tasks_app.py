import argparse
import fcntl
import json
import os
import sys
import tempfile
from contextlib import contextmanager
from datetime import date
from pathlib import Path

try:
    from models import Task
except ImportError:
    from src.models import Task

ARREL = Path(__file__).resolve().parent.parent
FITXER = ARREL / "data" / "tasks.json"
FORMAT_DATA = "YYYY-MM-DD"


def _data_iso(valor):
    try:
        data = date.fromisoformat(valor)
    except ValueError:
        data = None
    if data is None or data.isoformat() != valor:
        raise argparse.ArgumentTypeError(
            f"la data ha de ser vàlida i tenir el format {FORMAT_DATA}"
        )
    return data


@contextmanager
def _bloqueig(directori):
    directori.mkdir(parents=True, exist_ok=True)
    fd = os.open(directori, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def _escriu(fitxer, tasques):
    directori = fitxer.parent
    dades = [tasca.a_registre() for tasca in tasques]
    fd, temporal = tempfile.mkstemp(dir=directori, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as sortida:
            json.dump(dades, sortida, ensure_ascii=False, indent=2)
            sortida.write("\n")
        os.replace(temporal, fitxer)
    except BaseException:
        if os.path.exists(temporal):
            os.unlink(temporal)
        raise


def _llegeix(fitxer):
    if not fitxer.exists():
        _escriu(fitxer, [])
        return []
    with fitxer.open(encoding="utf-8") as entrada:
        dades = json.load(entrada)
    if not isinstance(dades, list):
        raise ValueError("El registre no és una llista JSON.")
    return [Task.des_de_registre(registre) for registre in dades]


def _afegeix(titol, assignatura, data_limit=None):
    with _bloqueig(FITXER.parent):
        tasques = _llegeix(FITXER)
        nou_id = max((tasca.id for tasca in tasques), default=0) + 1
        tasca = Task(nou_id, titol, assignatura, data_limit=data_limit)
        _escriu(FITXER, tasques + [tasca])
        print(f"Tasca [ID: {nou_id}] creada amb èxit")


def _llista():
    with _bloqueig(FITXER.parent):
        tasques = _llegeix(FITXER)
    if not tasques:
        print("Registre de tasques buit.")
        return
    for tasca in tasques:
        print(
            f"[{tasca.id}] {tasca.titol} ({tasca.assignatura}) "
            f"- estat: {tasca.estat}"
        )


def main(argv=None):
    analitzador = argparse.ArgumentParser(prog="tasks_app")
    ordres = analitzador.add_subparsers(dest="ordre", required=True)

    afegir = ordres.add_parser("add")
    afegir.add_argument("--title", required=True)
    afegir.add_argument("--subject", required=True)
    afegir.add_argument("--due", type=_data_iso, metavar=FORMAT_DATA)

    ordres.add_parser("list")

    arguments = analitzador.parse_args(argv)

    try:
        if arguments.ordre == "add":
            _afegeix(arguments.title, arguments.subject, arguments.due)
        else:
            _llista()
    except (OSError, ValueError, KeyError, TypeError):
        print(
            "No s'ha pogut llegir o escriure el registre de tasques.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
