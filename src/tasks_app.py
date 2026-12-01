import argparse
import fcntl
import json
import os
import sys
import tempfile
from contextlib import contextmanager
from dataclasses import replace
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


class IdNoTrobat(Exception):
    def __init__(self, id_tasca):
        super().__init__(id_tasca)
        self.id_tasca = id_tasca


def _actualitza(id_tasca, **canvis):
    with _bloqueig(FITXER.parent):
        if not FITXER.exists():
            raise IdNoTrobat(id_tasca)
        tasques = _llegeix(FITXER)
        for index, tasca in enumerate(tasques):
            if tasca.id == id_tasca:
                actualitzada = replace(tasca, **canvis)
                if actualitzada != tasca:
                    tasques[index] = actualitzada
                    _escriu(FITXER, tasques)
                return actualitzada
        raise IdNoTrobat(id_tasca)


def _afegeix(titol, assignatura, data_limit=None):
    with _bloqueig(FITXER.parent):
        tasques = _llegeix(FITXER)
        nou_id = max((tasca.id for tasca in tasques), default=0) + 1
        tasca = Task(nou_id, titol, assignatura, data_limit=data_limit)
        _escriu(FITXER, tasques + [tasca])
        print(f"Tasca [ID: {nou_id}] creada amb èxit")


def _canvis_edicio(arguments):
    canvis = {}
    if arguments.title is not None:
        canvis["titol"] = arguments.title
    if arguments.subject is not None:
        canvis["assignatura"] = arguments.subject
    if arguments.status is not None:
        canvis["estat"] = arguments.status
    if arguments.due is not None:
        canvis["data_limit"] = arguments.due
    if arguments.clear_due:
        canvis["data_limit"] = None
    return canvis


def _edita(id_tasca, **canvis):
    tasca = _actualitza(id_tasca, **canvis)
    print(f"Tasca [ID: {tasca.id}] actualitzada.")


def _completa(id_tasca):
    tasca = _actualitza(id_tasca, estat="completada")
    print(f"Tasca [ID: {tasca.id}] completada.")


def _avis(tasca, referencia):
    if tasca.estat != "pendent" or tasca.data_limit is None:
        return ""
    if tasca.data_limit < referencia:
        return " [CADUCADA]"
    if (tasca.data_limit - referencia).days <= 6:
        return " [URGENT]"
    return ""


def _llista():
    with _bloqueig(FITXER.parent):
        tasques = _llegeix(FITXER)
    if not tasques:
        print("Registre de tasques buit.")
        return
    referencia = date.today()
    for tasca in tasques:
        linia = (
            f"[{tasca.id}] {tasca.titol} ({tasca.assignatura}) "
            f"- estat: {tasca.estat}"
        )
        if tasca.data_limit is not None:
            linia += f" - data límit: {tasca.data_limit.isoformat()}"
        linia += _avis(tasca, referencia)
        print(linia)


def main(argv=None):
    analitzador = argparse.ArgumentParser(prog="tasks_app")
    ordres = analitzador.add_subparsers(dest="ordre", required=True)

    afegir = ordres.add_parser("add")
    afegir.add_argument("--title", required=True)
    afegir.add_argument("--subject", required=True)
    afegir.add_argument("--due", type=_data_iso, metavar=FORMAT_DATA)

    editar = ordres.add_parser("edit")
    editar.add_argument("--id", type=int, required=True)
    editar.add_argument("--title")
    editar.add_argument("--subject")
    editar.add_argument("--status", choices=["pendent", "completada"])
    limits = editar.add_mutually_exclusive_group()
    limits.add_argument("--due", type=_data_iso, metavar=FORMAT_DATA)
    limits.add_argument("--clear-due", action="store_true")

    completar = ordres.add_parser("complete")
    completar.add_argument("--id", type=int, required=True)

    ordres.add_parser("list")

    arguments = analitzador.parse_args(argv)

    try:
        if arguments.ordre == "add":
            _afegeix(arguments.title, arguments.subject, arguments.due)
        elif arguments.ordre == "edit":
            canvis = _canvis_edicio(arguments)
            if not canvis:
                print(
                    "Cal indicar almenys una opció per editar la tasca.",
                    file=sys.stderr,
                )
                return 1
            _edita(arguments.id, **canvis)
        elif arguments.ordre == "complete":
            _completa(arguments.id)
        else:
            _llista()
    except IdNoTrobat as error:
        print(
            f"No s'ha trobat cap tasca amb l'ID {error.id_tasca}.",
            file=sys.stderr,
        )
        return 1
    except (OSError, ValueError, KeyError, TypeError):
        print(
            "No s'ha pogut llegir o escriure el registre de tasques.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
