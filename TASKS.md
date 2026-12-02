# TASKS.md — Tasks_app

## Sprint 1 — Creació i llistat de tasques

- [x] **1.1.** Crear els directoris `src/`, `test/` i `data/` i el fitxer inicial `data/tasks.json` amb `[]`. Comprovar que el fitxer conté una llista JSON buida. Requisits RF-01 i RF-02. Sense dependències.
- [x] **1.2.** Implementar el model `Task` i la seva conversió a i des de JSON a `src/models.py`. Requisits RF-01 i RF-03. Depèn de l'1.1.
- [x] **1.3.** Implementar `add` i `list` a `src/tasks_app.py`, inclosa la inicialització del registre si falta. Requisits RF-01 a RF-04. Depèn de l'1.2.
- [x] **1.4.** Implementar les proves d'integració dels escenaris GS-01 a GS-04 a `test/test_tasks_app.py`. Requisits RF-01 a RF-04. Depèn de l'1.3.
- [x] **1.5.** Validar el sprint dins del contenidor amb `python3 -m pytest test`. Escenaris GS-01 a GS-04. Depèn de l'1.4.

## Sprint 2 — Dates límit, edició i finalització de tasques

- [x] **2.1.** Afegir la data límit opcional al model `Task` i adaptar la lectura i l'escriptura del registre als formats dels sprints 1 i 2. Requisit RF-05. Depèn de l'1.5.
- [x] **2.2.** Acceptar i validar `--due` a `add`, i desar la data límit de la nova tasca. Requisits RF-06 i RF-07. Escenaris GS-05 i GS-06 (`add`). Depèn de la 2.1.
- [x] **2.3.** Implementar l'ordre `edit --id` amb actualització parcial i validació d'opcions, data i ID. Requisits RF-05 i RF-07 a RF-09, i RF-11. Escenaris GS-06 i GS-10 (`edit`), GS-07, GS-08 i GS-11. Depèn de la 2.2.
- [x] **2.4.** Implementar l'ordre `complete --id` reutilitzant l'actualització pel mateix identificador. Requisits RF-10 i RF-11. Escenaris GS-09 i GS-10 (`complete`). Depèn de la 2.3.
- [x] **2.5.** Mostrar la data límit i l'avís corresponent a `list` amb una sola data local de referència. Requisits RF-12 a RF-15. Escenari GS-12. Depèn de la 2.1.
- [x] **2.6.** Afegir les proves d'alta amb data límit i d'alta rebutjada per data incorrecta a `test/test_sprint_2.py`. Requisits RF-05 a RF-07. Escenaris GS-05 i GS-06 (`add`). Depèn de la 2.2.
- [x] **2.7.** Afegir les proves d'edició i finalització a `test/test_sprint_2.py`. Requisits RF-05 i RF-07 a RF-11. Escenaris GS-06 (`edit`) i GS-07 a GS-11. Depèn de la 2.4 i la 2.6.
- [x] **2.8.** Afegir les proves dels avisos del llistat amb un dia de referència fix a `test/test_sprint_2.py`. Requisits RF-12 a RF-15. Escenari GS-12. Depèn de la 2.5 i la 2.7.
- [x] **2.9.** Validar els sprints 1 i 2 dins del contenidor amb `python3 -m pytest test`. Requisits RF-01 a RF-15. Escenaris GS-01 a GS-12. Depèn de la 2.8.

## Sprint 3 — Resum i filtres del llistat

- [x] **3.1.** Implementar el resum global `list --summary` i reutilitzar la classificació de terminis del Sprint 2. Requisit RF-16. Escenaris GS-13 i GS-14. Depèn de la 2.9.
- [x] **3.2.** Implementar `list --subject`, la resposta quan no hi ha coincidències i la incompatibilitat amb el resum. Requisits RF-17, RF-20 i RF-21. Escenaris GS-15 a GS-17 (assignatura). Depèn de la 3.1.
- [ ] **3.3.** Implementar `list --keyword` i combinar els dos filtres mantenint l'ordre i el format del llistat. Requisits RF-18 a RF-21. Escenaris GS-15 i GS-17 (paraula clau). Depèn de la 3.2.
- [ ] **3.4.** Implementar les proves de resum i filtres a `test/test_sprint_3.py`. Requisits RF-16 a RF-21. Escenaris GS-13 a GS-17. Depèn de la 3.3.
- [ ] **3.5.** Validar els tres sprints al contenidor amb `python3 -m pytest test`. Escenaris GS-01 a GS-17. Depèn de la 3.4.
