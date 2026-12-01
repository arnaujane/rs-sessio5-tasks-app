# TASKS.md — Tasks_app

## Sprint 1 — Creació i llistat de tasques

- [x] **1.1.** Crear els directoris `src/`, `test/` i `data/` i el fitxer inicial `data/tasks.json` amb `[]`. Comprovar que el fitxer conté una llista JSON buida. Requisits RF-01 i RF-02. Sense dependències.
- [x] **1.2.** Implementar el model `Task` i la seva conversió a i des de JSON a `src/models.py`. Requisits RF-01 i RF-03. Depèn de l'1.1.
- [x] **1.3.** Implementar `add` i `list` a `src/tasks_app.py`, inclosa la inicialització del registre si falta. Requisits RF-01 a RF-04. Depèn de l'1.2.
- [ ] **1.4.** Implementar les proves d'integració dels escenaris GS-01 a GS-04 a `test/test_tasks_app.py`. Requisits RF-01 a RF-04. Depèn de l'1.3.
- [ ] **1.5.** Validar el sprint dins del contenidor amb `python3 -m pytest test`. Escenaris GS-01 a GS-04. Depèn de l'1.4.
