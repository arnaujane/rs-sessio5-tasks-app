import os
import subprocess
import sys
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exemple_consola.py")
MISSATGE_ERROR = "Crida incorrecta. Utilitza 'exemple_consola [valor entre 1 i 9]"


def executar(*args):
    resultat = subprocess.run(
        [sys.executable, SCRIPT, *args],
        capture_output=True,
        text=True,
        check=False,
    )
    return resultat.stdout.rstrip("\n")


class TestExempleConsola(unittest.TestCase):
    def test_sense_parametre(self):
        self.assertEqual(executar(), MISSATGE_ERROR)

    def test_parametres_invalid(self):
        for valor in ("0", "10", "-1", "a", "1.5", "", "123"):
            with self.subTest(valor=valor):
                self.assertEqual(executar(valor), MISSATGE_ERROR)

    def test_mes_d_un_parametre(self):
        self.assertEqual(executar("2", "3"), MISSATGE_ERROR)

    def test_valors_valids(self):
        for digit in range(1, 10):
            with self.subTest(digit=digit):
                fila = str(digit) * digit
                esperat = "\n".join([fila] * digit)
                self.assertEqual(executar(str(digit)), esperat)


if __name__ == "__main__":
    unittest.main()
