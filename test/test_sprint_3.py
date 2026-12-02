from datetime import date

import pytest

from src import tasks_app
from test_tasks_app import desa_tasques, executa, projecte


def _tasca(id_tasca, titol, assignatura, estat="pendent", termini=None):
    registre = {
        "id": id_tasca,
        "titol": titol,
        "assignatura": assignatura,
        "estat": estat,
    }
    if termini is not None:
        registre["data_limit"] = termini
    return registre


def test_gs13_comptar_tasques_i_avisos(projecte, monkeypatch, capsys):
    fitxer = desa_tasques(
        projecte,
        [
            _tasca(1, "Primer exercici", "RS", termini="2027-01-14"),
            _tasca(2, "Segon exercici", "RS", termini="2027-01-15"),
            _tasca(3, "Examen", "SO", termini="2027-01-22"),
            _tasca(4, "Lectura", "SO"),
            _tasca(5, "Pràctica antiga", "RS", "completada", "2027-01-14"),
        ],
    )

    class DataFixada(date):
        @classmethod
        def today(cls):
            return date(2027, 1, 15)

    monkeypatch.setattr(tasks_app, "date", DataFixada)
    monkeypatch.setattr(tasks_app, "FITXER", fitxer)

    assert tasks_app.main(["list", "--summary"]) == 0
    resultat = capsys.readouterr()
    assert resultat.err == ""
    assert resultat.out == (
        "Total: 5\nPendents: 4\nCompletades: 1\nCaducades: 1\nUrgents: 1\n"
    )


def test_gs14_mostrar_resum_buit(projecte):
    desa_tasques(projecte, [])

    resultat = executa(projecte, "list", "--summary")

    assert resultat.returncode == 0, resultat.stderr
    assert resultat.stdout == (
        "Total: 0\nPendents: 0\nCompletades: 0\nCaducades: 0\nUrgents: 0\n"
    )


@pytest.mark.parametrize(
    "arguments, ids",
    [
        (("--subject", "rs"), (1, 3)),
        (("--keyword", "EXAMEN"), (1, 2)),
        (("--subject", "rs", "--keyword", "EXAMEN"), (1,)),
        (("--keyword", "pràc"), (3,)),
        (("--keyword", "prac"), ()),
        (("--subject", "ALT"), ()),
        (("--keyword", "Projecte"), ()),
    ],
)
def test_gs15_filtrar_registre(projecte, arguments, ids):
    desa_tasques(
        projecte,
        [
            _tasca(1, "Examen parcial", "RS"),
            _tasca(2, "Repàs examen", "SO", "completada"),
            _tasca(3, "Pràctica", "RS"),
            _tasca(4, "Problemes", "RSB"),
        ],
    )
    linies = {
        1: "[1] Examen parcial (RS) - estat: pendent\n",
        2: "[2] Repàs examen (SO) - estat: completada\n",
        3: "[3] Pràctica (RS) - estat: pendent\n",
    }

    resultat = executa(projecte, "list", *arguments)

    assert resultat.returncode == 0, resultat.stderr
    esperat = (
        "".join(linies[id_tasca] for id_tasca in ids)
        if ids else "Cap tasca coincideix amb els filtres.\n"
    )
    assert resultat.stdout == esperat


def test_gs16_filtrar_registre_buit(projecte):
    desa_tasques(projecte, [])

    resultat = executa(projecte, "list", "--subject", "RS")

    assert resultat.returncode == 0, resultat.stderr
    assert resultat.stdout == "Cap tasca coincideix amb els filtres.\n"


@pytest.mark.parametrize("opcions", [("--subject", "RS"), ("--keyword", "ús")])
def test_gs17_rebutjar_resum_i_filtre(projecte, opcions):
    fitxer = desa_tasques(projecte, [_tasca(1, "Cas d’ús", "RS")])
    original = fitxer.read_bytes()

    resultat = executa(projecte, "list", "--summary", *opcions)

    assert resultat.returncode != 0
    assert resultat.stdout == ""
    assert "El resum global és incompatible amb els filtres." in resultat.stderr
    assert fitxer.read_bytes() == original
