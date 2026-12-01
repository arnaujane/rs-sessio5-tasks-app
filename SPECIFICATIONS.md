# SPECIFICATIONS.md — Tasks_app

## Visió general

Tasks_app és una aplicació de consola que permet a l'estudiant organitzar les seves tasques acadèmiques.

## Sprint 1 — Creació i llistat de tasques (v1.0)

L'aplicació crea un registre local si cal, permet afegir tasques pendents i mostra les tasques registrades.

### Històries d'usuari

- **US-01.** Com a estudiant, vull afegir una tasca amb títol i assignatura per tal de recordar els meus deures.
- **US-02.** Com a estudiant, vull consultar les tasques registrades i el seu estat per tal d'organitzar el meu temps.

### Model de dades

```mermaid
classDiagram
    class Tasca {
        +int id
        +string títol
        +string assignatura
        +string estat
    }
```

### Requisits funcionals

- **RF-01 (US-01, US-02).** El sistema Tasks_app ha de desar les tasques registrades a `data/tasks.json` com una llista JSON.
- **RF-02 (US-01, US-02).** Si `data/tasks.json` no existeix quan l'estudiant executa `add` o `list`, el sistema Tasks_app ha de crear el fitxer amb una llista JSON buida (`[]`) abans de processar l'ordre.
- **RF-03 (US-01).** El sistema Tasks_app ha de permetre a l'estudiant registrar una tasca amb un identificador enter únic, el títol i l'assignatura indicats i l'estat `pendent` mitjançant l'ordre `add --title <títol> --subject <assignatura>`.
- **RF-04 (US-02).** El sistema Tasks_app ha de permetre a l'estudiant mostrar l'identificador, el títol, l'assignatura i l'estat de totes les tasques registrades mitjançant l'ordre `list`. Si el registre és buit, el sistema ha de mostrar `Registre de tasques buit.`.

### Criteris d'acceptació

```gherkin
Feature: Creació i llistat de tasques acadèmiques

  @GS-01 @RF-01 @RF-03
  Scenario: Crear una tasca en un registre buit
    Given un fitxer "data/tasks.json" amb una llista JSON buida
    When l'estudiant executa "python3 src/tasks_app.py add --title 'Pràctica 1' --subject 'RS'"
    Then el sistema mostra "Tasca [ID: 1] creada amb èxit"
    And el fitxer "data/tasks.json" conté una tasca amb les dades següents
      | id | títol      | assignatura | estat   |
      | 1  | Pràctica 1 | RS          | pendent |

  @GS-02 @RF-04
  Scenario: Llistar un registre existent buit
    Given un fitxer "data/tasks.json" amb una llista JSON buida
    When l'estudiant executa "python3 src/tasks_app.py list"
    Then el sistema mostra "Registre de tasques buit."

  @GS-03 @RF-04
  Scenario: Llistar totes les tasques registrades
    Given un fitxer "data/tasks.json" amb les tasques següents
      | id | títol          | assignatura | estat   |
      | 1  | Pràctica 1     | RS          | pendent |
      | 2  | Examen parcial | SO          | pendent |
    When l'estudiant executa "python3 src/tasks_app.py list"
    Then el sistema mostra
      """
      [1] Pràctica 1 (RS) - estat: pendent
      [2] Examen parcial (SO) - estat: pendent
      """

  @GS-04 @RF-02 @RF-04
  Scenario: Inicialitzar el registre quan es llista per primer cop
    Given que el fitxer "data/tasks.json" no existeix
    When l'estudiant executa "python3 src/tasks_app.py list"
    Then el fitxer "data/tasks.json" existeix i conté la llista JSON buida
    And el sistema mostra "Registre de tasques buit."
```
