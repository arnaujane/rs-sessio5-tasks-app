import json

import pytest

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
