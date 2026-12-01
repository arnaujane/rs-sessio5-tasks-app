import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ARREL = Path(__file__).resolve().parent.parent
FITXERS_FONT = ("tasks_app.py", "models.py")


@pytest.fixture
def projecte(tmp_path):
    origen = ARREL / "src"
    desti = tmp_path / "src"
    desti.mkdir()
    for nom in FITXERS_FONT:
        shutil.copy2(origen / nom, desti / nom)
    (tmp_path / "data").mkdir()
    return tmp_path


def executa(projecte, *arguments):
    return subprocess.run(
        [sys.executable, "-B", str(projecte / "src" / "tasks_app.py"), *arguments],
        cwd=projecte,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=30,
    )


def desa_tasques(projecte, tasques):
    fitxer = projecte / "data" / "tasks.json"
    fitxer.write_text(
        json.dumps(tasques, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return fitxer


def test_gs01_crear_tasca_en_registre_buit(projecte):
    fitxer = desa_tasques(projecte, [])

    resultat = executa(
        projecte, "add", "--title", "Pràctica 1", "--subject", "RS"
    )

    assert resultat.returncode == 0, resultat.stderr
    assert resultat.stdout == "Tasca [ID: 1] creada amb èxit\n"
    assert resultat.stderr == ""

    registre = json.loads(fitxer.read_text(encoding="utf-8"))
    assert registre == [
        {
            "id": 1,
            "titol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
        }
    ]


def test_gs02_llistar_registre_existent_buit(projecte):
    desa_tasques(projecte, [])

    resultat = executa(projecte, "list")

    assert resultat.returncode == 0, resultat.stderr
    assert resultat.stdout == "Registre de tasques buit.\n"


def test_gs03_llistar_totes_les_tasques(projecte):
    desa_tasques(
        projecte,
        [
            {
                "id": 1,
                "titol": "Pràctica 1",
                "assignatura": "RS",
                "estat": "pendent",
            },
            {
                "id": 2,
                "titol": "Examen parcial",
                "assignatura": "SO",
                "estat": "pendent",
            },
        ],
    )

    resultat = executa(projecte, "list")

    assert resultat.returncode == 0, resultat.stderr
    assert resultat.stdout == (
        "[1] Pràctica 1 (RS) - estat: pendent\n"
        "[2] Examen parcial (SO) - estat: pendent\n"
    )


def test_gs04_inicialitzar_registre_en_llistar_per_primer_cop(projecte):
    fitxer = projecte / "data" / "tasks.json"
    assert not fitxer.exists()

    resultat = executa(projecte, "list")

    assert resultat.returncode == 0, resultat.stderr
    assert resultat.stdout == "Registre de tasques buit.\n"
    assert fitxer.exists()
    assert json.loads(fitxer.read_text(encoding="utf-8")) == []
