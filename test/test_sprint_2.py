import json
from datetime import date

import pytest

from src import tasks_app
from test_tasks_app import desa_tasques, executa, projecte


def test_gs05_crear_tasca_amb_data_limit(projecte):
    fitxer = desa_tasques(projecte, [])

    resultat = executa(
        projecte,
        "add",
        "--title",
        "Pràctica",
        "--subject",
        "RS",
        "--due",
        "2027-01-20",
    )

    assert resultat.returncode == 0, resultat.stderr
    assert resultat.stdout == "Tasca [ID: 1] creada amb èxit\n"
    assert resultat.stderr == ""

    registre = json.loads(fitxer.read_text(encoding="utf-8"))
    assert registre == [
        {
            "id": 1,
            "titol": "Pràctica",
            "assignatura": "RS",
            "estat": "pendent",
            "data_limit": "2027-01-20",
        }
    ]


@pytest.mark.parametrize("due", ["20270120", "2027-02-29"])
def test_gs06_rebutjar_alta_amb_data_incorrecta(projecte, due):
    fitxer = desa_tasques(
        projecte,
        [
            {
                "id": 1,
                "titol": "Pràctica",
                "assignatura": "RS",
                "estat": "pendent",
            }
        ],
    )
    bytes_originals = fitxer.read_bytes()

    resultat = executa(
        projecte,
        "add",
        "--title",
        "Examen",
        "--subject",
        "SO",
        "--due",
        due,
    )

    assert resultat.returncode != 0
    assert resultat.stdout == ""
    assert "argument --due:" in resultat.stderr
    assert "YYYY-MM-DD" in resultat.stderr
    assert fitxer.read_bytes() == bytes_originals


@pytest.mark.parametrize("due", ["20270120", "2027-04-31"])
def test_gs06_rebutjar_edicio_amb_data_incorrecta(projecte, due):
    fitxer = desa_tasques(
        projecte,
        [
            {
                "id": 1,
                "titol": "Pràctica",
                "assignatura": "RS",
                "estat": "pendent",
            }
        ],
    )
    bytes_originals = fitxer.read_bytes()

    resultat = executa(projecte, "edit", "--id", "1", "--due", due)

    assert resultat.returncode != 0
    assert resultat.stdout == ""
    assert "argument --due:" in resultat.stderr
    assert "YYYY-MM-DD" in resultat.stderr
    assert fitxer.read_bytes() == bytes_originals


def test_gs07_editar_els_camps_d_una_tasca(projecte):
    fitxer = desa_tasques(
        projecte,
        [
            {
                "id": 1,
                "titol": "Pràctica",
                "assignatura": "RS",
                "estat": "pendent",
            }
        ],
    )

    resultat = executa(
        projecte,
        "edit",
        "--id",
        "1",
        "--title",
        "Examen",
        "--subject",
        "SO",
        "--due",
        "2027-01-25",
        "--status",
        "completada",
    )

    assert resultat.returncode == 0, resultat.stderr
    assert resultat.stdout == "Tasca [ID: 1] actualitzada.\n"
    assert resultat.stderr == ""

    registre = json.loads(fitxer.read_text(encoding="utf-8"))
    assert registre == [
        {
            "id": 1,
            "titol": "Examen",
            "assignatura": "SO",
            "estat": "completada",
            "data_limit": "2027-01-25",
        }
    ]


def test_gs08_treure_la_data_limit_i_conservar_la_resta(projecte):
    fitxer = desa_tasques(
        projecte,
        [
            {
                "id": 1,
                "titol": "Pràctica",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": "2027-01-20",
            }
        ],
    )

    resultat = executa(projecte, "edit", "--id", "1", "--clear-due")

    assert resultat.returncode == 0, resultat.stderr
    assert resultat.stdout == "Tasca [ID: 1] actualitzada.\n"
    assert resultat.stderr == ""

    registre = json.loads(fitxer.read_text(encoding="utf-8"))
    assert registre == [
        {
            "id": 1,
            "titol": "Pràctica",
            "assignatura": "RS",
            "estat": "pendent",
        }
    ]
    assert "data_limit" not in registre[0]


def test_gs09_completar_una_tasca_dues_vegades(projecte):
    fitxer = desa_tasques(
        projecte,
        [
            {
                "id": 1,
                "titol": "Pràctica",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": "2027-01-20",
            }
        ],
    )

    primer = executa(projecte, "complete", "--id", "1")
    assert primer.returncode == 0, primer.stderr
    assert primer.stdout == "Tasca [ID: 1] completada.\n"
    assert primer.stderr == ""

    segon = executa(projecte, "complete", "--id", "1")
    assert segon.returncode == 0, segon.stderr
    assert segon.stdout == "Tasca [ID: 1] completada.\n"
    assert segon.stderr == ""

    registre = json.loads(fitxer.read_text(encoding="utf-8"))
    assert registre == [
        {
            "id": 1,
            "titol": "Pràctica",
            "assignatura": "RS",
            "estat": "completada",
            "data_limit": "2027-01-20",
        }
    ]


@pytest.mark.parametrize(
    "arguments",
    [
        ("edit", "--id", "99", "--title", "Examen"),
        ("complete", "--id", "99"),
    ],
)
def test_gs10_rebutjar_operacio_sobre_un_id_desconegut(projecte, arguments):
    fitxer = desa_tasques(
        projecte,
        [
            {
                "id": 1,
                "titol": "Pràctica",
                "assignatura": "RS",
                "estat": "pendent",
            }
        ],
    )
    bytes_originals = fitxer.read_bytes()

    resultat = executa(projecte, *arguments)

    assert resultat.returncode != 0
    assert resultat.stdout == ""
    assert "No s'ha trobat" in resultat.stderr
    assert "ID 99" in resultat.stderr
    assert fitxer.read_bytes() == bytes_originals


@pytest.mark.parametrize(
    "arguments, fragments",
    [
        (("edit", "--id", "1"), ("Cal indicar almenys una opció",)),
        (
            ("edit", "--id", "1", "--due", "2027-01-20", "--clear-due"),
            ("--due", "--clear-due"),
        ),
    ],
)
def test_gs11_rebutjar_edicio_sense_canvis_o_incompatible(
    projecte, arguments, fragments
):
    fitxer = desa_tasques(
        projecte,
        [
            {
                "id": 1,
                "titol": "Pràctica",
                "assignatura": "RS",
                "estat": "pendent",
            }
        ],
    )
    bytes_originals = fitxer.read_bytes()

    resultat = executa(projecte, *arguments)

    assert resultat.returncode != 0
    assert resultat.stdout == ""
    for fragment in fragments:
        assert fragment in resultat.stderr
    assert fitxer.read_bytes() == bytes_originals


@pytest.mark.parametrize(
    "estat, data_limit, linia",
    [
        (
            "pendent",
            "2027-01-14",
            "[1] Pràctica (RS) - estat: pendent - data límit: 2027-01-14 [CADUCADA]",
        ),
        (
            "pendent",
            "2027-01-15",
            "[1] Pràctica (RS) - estat: pendent - data límit: 2027-01-15 [URGENT]",
        ),
        (
            "pendent",
            "2027-01-21",
            "[1] Pràctica (RS) - estat: pendent - data límit: 2027-01-21 [URGENT]",
        ),
        (
            "pendent",
            "2027-01-22",
            "[1] Pràctica (RS) - estat: pendent - data límit: 2027-01-22",
        ),
        ("pendent", None, "[1] Pràctica (RS) - estat: pendent"),
        (
            "completada",
            "2027-01-14",
            "[1] Pràctica (RS) - estat: completada - data límit: 2027-01-14",
        ),
        (
            "completada",
            "2027-01-15",
            "[1] Pràctica (RS) - estat: completada - data límit: 2027-01-15",
        ),
    ],
)
def test_gs12_avis_del_llistat_amb_data_de_referencia_fixa(
    projecte, monkeypatch, capsys, estat, data_limit, linia
):
    tasca = {
        "id": 1,
        "titol": "Pràctica",
        "assignatura": "RS",
        "estat": estat,
    }
    if data_limit is not None:
        tasca["data_limit"] = data_limit
    fitxer = desa_tasques(projecte, [tasca])

    class DataFixa(date):
        @classmethod
        def today(cls):
            return date(2027, 1, 15)

    monkeypatch.setattr(tasks_app, "FITXER", fitxer)
    monkeypatch.setattr(tasks_app, "date", DataFixa)

    resultat = tasks_app.main(["list"])

    assert resultat == 0
    assert capsys.readouterr().out == linia + "\n"
