# AGENTS.md — Directives per a OpenCode

## Entorn i tecnologia

- Executa les comandes des de l'arrel del projecte dins del contenidor Docker.
- Fes servir Python 3.11 o posterior i la biblioteca estàndard.
- Implementa una interfície de línia d'ordres amb `argparse` o `cmd`.
- Desa les tasques a `data/tasks.json` en format JSON.
- Fes servir `pytest` per a les proves.

## Comandes de desenvolupament

- Executa l'aplicació amb `python3 src/tasks_app.py`.
- Executa totes les proves amb `python3 -m pytest test`.
- Executa les proves d'integració amb `python3 -m pytest test/test_tasks_app.py`.

## Convencions de codi

- Segueix PEP 8 i mantén els noms i comentaris en català.
- Desa els fitxers de text en UTF-8.
- Pren `SPECIFICATIONS.md` com a referència funcional de Tasks_app.

## Dates i persistència

- Mantén la compatibilitat amb els registres del Sprint 1 quan afegeixis la data límit opcional.
- Reutilitza la mateixa validació de dates per a `add` i `edit`.
- Avalua els avisos del llistat amb una sola data local de referència per execució.
- Fixa el dia de referència a les proves de caducitat i urgència i treballa amb còpies temporals del registre.

## Gestió de les tasques

1. Llegeix `SPECIFICATIONS.md` i `TASKS.md` i identifica la primera tasca pendent amb les dependències resoltes.
2. Canvia la casella de la tasca de `[ ]` a `[/]` abans de començar.
3. Executa una sola tasca per torn i limita els canvis als fitxers necessaris per completar-la.
4. Verifica el resultat amb els requisits i escenaris aplicables a la tasca actual.
5. Canvia la casella a `[x]` quan hagis fet i verificat la tasca.
6. Informa dels fitxers canviats i les verificacions fetes. Atura't i espera la revisió abans de continuar.

## Límits de desenvolupament

- Respecta l'abast del sprint i les decisions de `SPECIFICATIONS.md`.
- Mantén la configuració del contenidor i les dependències establertes.
- Utilitza dades d'exemple per a les proves i evita desar secrets al repositori.
- Deixa els commits a càrrec de la persona que revisa els canvis.
