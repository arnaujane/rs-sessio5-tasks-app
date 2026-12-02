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

## Sprint 2 — Dates límit, edició i finalització (v2.0)

Aquest increment afegeix una data límit opcional, l'edició i la finalització de tasques per ID, i els avisos de termini al llistat. Els escenaris del Sprint 1 es mantenen vigents.

### Històries d'usuari

- **US-03.** Com a estudiant, vull poder indicar una data límit quan afegeixo una tasca per tal de recordar quan l'he de lliurar.
- **US-04.** Com a estudiant, vull editar una tasca pel seu ID per tal de corregir les dades que hi he registrat.
- **US-05.** Com a estudiant, vull marcar una tasca com a completada per tal de deixar constància que l'he acabat.
- **US-06.** Com a estudiant, vull veure la data límit i els avisos de termini al llistat per tal de prioritzar les tasques pendents.

### Evolució del model de dades

Cada tasca pot tenir una data límit. El camp JSON `data_limit` conté una data de calendari en format `YYYY-MM-DD` quan n'hi ha una. Si el camp és absent, la tasca es considera sense data límit, inclosos els registres del Sprint 1. Els valors d'estat són `pendent` i `completada`.

### Requisits funcionals

- **RF-05 (US-03, US-04).** Si una tasca té data límit, el sistema Tasks_app ha de desar-la a la clau `data_limit` en format `YYYY-MM-DD`. Si la tasca és sense data límit, el sistema ha de representar-la amb la clau absent i ha de poder llegir els registres previs amb aquest format.
- **RF-06 (US-03).** El sistema Tasks_app ha de permetre a l'estudiant afegir a l'ordre `add` l'opció facultativa `--due YYYY-MM-DD` per registrar una tasca pendent amb data límit.
- **RF-07 (US-03, US-04).** Si el valor de `--due` a `add` o `edit` no coincideix exactament amb el format `YYYY-MM-DD` o no correspon a una data de calendari vàlida, el sistema Tasks_app ha de rebutjar l'ordre, indicar l'error a la sortida d'errors i retornar un codi diferent de zero, preservant el registre.
- **RF-08 (US-04).** El sistema Tasks_app ha de permetre a l'estudiant modificar el títol (`--title`), l'assignatura (`--subject`), la data límit (`--due` o `--clear-due`) i l'estat (`--status pendent` o `--status completada`) mitjançant `edit --id <ID>` i les opcions dels camps que vol editar. Si l'operació és correcta, el sistema ha de conservar l'ID i els camps omesos i mostrar `Tasca [ID: <ID>] actualitzada.`.
- **RF-09 (US-04).** Si l'estudiant executa `edit` sense indicar cap canvi o combina `--due` amb `--clear-due`, el sistema Tasks_app ha de rebutjar l'ordre, indicar l'error a la sortida d'errors i retornar un codi diferent de zero, preservant el registre.
- **RF-10 (US-05).** Quan l'estudiant executa `complete --id <ID>` per a una tasca existent, el sistema Tasks_app ha de desar-la amb estat `completada`, conservar-ne la resta de camps i mostrar `Tasca [ID: <ID>] completada.`. Si ja era completada, ha de confirmar el mateix resultat i conservar el contingut del registre.
- **RF-11 (US-04, US-05).** Si l'ID indicat a `edit` o `complete` no identifica cap tasca registrada, el sistema Tasks_app ha d'indicar a la sortida d'errors que no ha trobat l'ID, retornar un codi diferent de zero i preservar el registre.
- **RF-12 (US-06).** Quan l'estudiant executa `list`, el sistema Tasks_app ha d'afegir el text ` - data límit: YYYY-MM-DD` a la línia de cada tasca amb data límit, després de l'estat.
- **RF-13 (US-06).** Si una tasca pendent té data límit anterior a la data local actual, el sistema Tasks_app ha d'afegir ` [CADUCADA]` al final de la seva línia del llistat.
- **RF-14 (US-06).** Si una tasca pendent té data límit entre la data local actual i sis dies després, ambdós inclosos, el sistema Tasks_app ha d'afegir ` [URGENT]` al final de la seva línia del llistat.
- **RF-15 (US-06).** Si una tasca està completada, li manca la data límit o té una data límit situada a set dies o més de la data local actual, el sistema Tasks_app ha de mostrar-la sense avisos de termini.

### Criteris d'acceptació

```gherkin
Feature: Dates límit, edició i finalització de tasques

  @GS-05 @RF-05 @RF-06
  Scenario: Crear una tasca amb data límit
    Given un registre buit
    When l'estudiant executa "add --title Pràctica --subject RS --due 2027-01-20"
    Then el sistema mostra "Tasca [ID: 1] creada amb èxit"
    And el registre conté la tasca 1 amb títol "Pràctica", assignatura "RS", estat "pendent" i data_limit "2027-01-20"

  @GS-06 @RF-07
  Scenario Outline: Rebutjar una data amb format incorrecte o inexistent
    Given el registre conté la tasca 1 amb títol "Pràctica", assignatura "RS" i estat "pendent"
    When l'estudiant executa "<ordre>"
    Then el sistema indica l'error de data a la sortida d'errors i retorna un codi diferent de zero
    And el fitxer del registre conserva el seu contingut original

    Examples:
      | ordre                                                  |
      | add --title Examen --subject SO --due 20270120            |
      | add --title Examen --subject SO --due 2027-02-29          |
      | edit --id 1 --due 20270120                                |
      | edit --id 1 --due 2027-04-31                              |

  @GS-07 @RF-05 @RF-08
  Scenario: Editar els camps d'una tasca identificada
    Given el registre conté la tasca 1 amb títol "Pràctica", assignatura "RS" i estat "pendent"
    When l'estudiant executa "edit --id 1 --title Examen --subject SO --due 2027-01-25 --status completada"
    Then el sistema mostra "Tasca [ID: 1] actualitzada."
    And la tasca 1 queda registrada amb títol "Examen", assignatura "SO", estat "completada" i data_limit "2027-01-25"

  @GS-08 @RF-05 @RF-08
  Scenario: Treure la data límit i conservar la resta de camps
    Given el registre conté la tasca 1 amb títol "Pràctica", assignatura "RS", estat "pendent" i data_limit "2027-01-20"
    When l'estudiant executa "edit --id 1 --clear-due"
    Then el sistema mostra "Tasca [ID: 1] actualitzada."
    And el registre de la tasca 1 conté títol "Pràctica", assignatura "RS" i estat "pendent", amb la clau data_limit absent

  @GS-09 @RF-10
  Scenario: Completar una tasca i repetir l'ordre
    Given el registre conté la tasca 1 amb títol "Pràctica", assignatura "RS", estat "pendent" i data_limit "2027-01-20"
    When l'estudiant executa "complete --id 1" dues vegades consecutives
    Then el sistema mostra "Tasca [ID: 1] completada." a cada execució
    And el registre conté una sola tasca amb ID 1, títol "Pràctica", assignatura "RS", estat "completada" i data_limit "2027-01-20"

  @GS-10 @RF-11
  Scenario Outline: Rebutjar una operació sobre un ID desconegut
    Given el registre conté només la tasca amb ID 1
    When l'estudiant executa "<ordre>"
    Then el sistema indica a la sortida d'errors que no ha trobat l'ID 99 i retorna un codi diferent de zero
    And el fitxer del registre conserva el seu contingut original

    Examples:
      | ordre                          |
      | edit --id 99 --title Examen    |
      | complete --id 99               |

  @GS-11 @RF-09
  Scenario Outline: Rebutjar una edició sense canvis o amb opcions incompatibles
    Given el registre conté la tasca 1 amb títol "Pràctica", assignatura "RS" i estat "pendent"
    When l'estudiant executa "<ordre>"
    Then el sistema indica l'error a la sortida d'errors i retorna un codi diferent de zero
    And el fitxer del registre conserva el seu contingut original

    Examples:
      | ordre                                          |
      | edit --id 1                                    |
      | edit --id 1 --due 2027-01-20 --clear-due          |

  @GS-12 @RF-05 @RF-12 @RF-13 @RF-14 @RF-15
  Scenario Outline: Mostrar l'avís segons la data límit i l'estat
    Given la data local del sistema és 2027-01-15
    And el registre conté una tasca amb ID 1, títol "Pràctica", assignatura "RS", estat "<estat>" i data límit "<data>"
    When l'estudiant executa "list"
    Then el sistema mostra exactament la línia "<sortida>"

    Examples:
      | estat      | data       | sortida                                                                |
      | pendent    | 2027-01-14 | [1] Pràctica (RS) - estat: pendent - data límit: 2027-01-14 [CADUCADA]   |
      | pendent    | 2027-01-15 | [1] Pràctica (RS) - estat: pendent - data límit: 2027-01-15 [URGENT]     |
      | pendent    | 2027-01-21 | [1] Pràctica (RS) - estat: pendent - data límit: 2027-01-21 [URGENT]     |
      | pendent    | 2027-01-22 | [1] Pràctica (RS) - estat: pendent - data límit: 2027-01-22              |
      | pendent    | sense data | [1] Pràctica (RS) - estat: pendent                                     |
      | completada | 2027-01-14 | [1] Pràctica (RS) - estat: completada - data límit: 2027-01-14           |
      | completada | 2027-01-15 | [1] Pràctica (RS) - estat: completada - data límit: 2027-01-15           |
```

## Sprint 3 — Resum i filtres del llistat (v3.0)

Aquest increment afegeix el resum global i dos filtres a `list`. El format de cada tasca i les regles dels avisos del Sprint 2 continuen vigents.

### Històries d'usuari

- **US-07.** Com a estudiant, vull consultar un resum del registre per tal de saber quantes tasques tinc en cada estat de seguiment.
- **US-08.** Com a estudiant, vull llistar les tasques d'una assignatura per tal de centrar-me en la seva feina.
- **US-09.** Com a estudiant, vull cercar una paraula clau al títol per tal de trobar les tasques relacionades.

### Requisits funcionals

- **RF-16 (US-07).** Quan l'estudiant executa `list --summary`, el sistema Tasks_app ha de mostrar cinc línies amb els recomptes del registre, en l'ordre `Total`, `Pendents`, `Completades`, `Caducades` i `Urgents`. Ha de comptar les caducades i urgents entre les pendents amb les regles RF-13 a RF-15 i una sola data local de referència. Si el registre és buit, ha de mostrar zero per a cada recompte.
- **RF-17 (US-08).** Quan l'estudiant executa `list --subject <assignatura>`, el sistema Tasks_app ha de mostrar les tasques amb una assignatura igual al valor indicat, ignorant diferències de majúscules i minúscules.
- **RF-18 (US-09).** Quan l'estudiant executa `list --keyword <text>`, el sistema Tasks_app ha de mostrar les tasques amb el text indicat inclòs al títol, ignorant diferències de majúscules i minúscules.
- **RF-19 (US-08, US-09).** Si l'estudiant combina els dos filtres, el sistema Tasks_app ha de mostrar només les tasques que compleixin tots dos criteris. El llistat filtrat ha de conservar l'ordre del registre i el format de la versió 2.0.
- **RF-20 (US-08, US-09).** Si l'estudiant aplica un filtre i cap tasca hi coincideix, el sistema Tasks_app ha de mostrar `Cap tasca coincideix amb els filtres.`.
- **RF-21 (US-07, US-08, US-09).** Si l'estudiant combina `--summary` amb `--subject` o `--keyword`, el sistema Tasks_app ha de rebutjar l'ordre amb un missatge a la sortida d'errors i un codi diferent de zero, preservant el registre.

Els filtres comparen el text Unicode conservant els accents. El resum és sempre global.

### Criteris d'acceptació

```gherkin
Feature: Resum i filtres de tasques

  @GS-13 @RF-16
  Scenario: Comptar les tasques i els avisos del registre
    Given la data local del sistema és 2027-01-15
    And el registre conté cinc tasques amb les dades següents
      | id | títol            | assignatura | estat      | data límit |
      | 1  | Primer exercici  | RS          | pendent    | 2027-01-14 |
      | 2  | Segon exercici   | RS          | pendent    | 2027-01-15 |
      | 3  | Examen           | SO          | pendent    | 2027-01-22 |
      | 4  | Lectura          | SO          | pendent    | sense data |
      | 5  | Pràctica antiga  | RS          | completada | 2027-01-14 |
    When l'estudiant executa "list --summary"
    Then el sistema mostra
      """
      Total: 5
      Pendents: 4
      Completades: 1
      Caducades: 1
      Urgents: 1
      """

  @GS-14 @RF-16
  Scenario: Mostrar el resum d'un registre buit
    Given un registre buit
    When l'estudiant executa "list --summary"
    Then el sistema mostra
      """
      Total: 0
      Pendents: 0
      Completades: 0
      Caducades: 0
      Urgents: 0
      """

  @GS-15 @RF-17 @RF-18 @RF-19 @RF-20
  Scenario Outline: Filtrar el registre amb els criteris demanats
    Given un registre amb les tasques següents en aquest ordre
      | id | títol          | assignatura | estat      |
      | 1  | Examen parcial | RS          | pendent    |
      | 2  | Repàs examen   | SO          | completada |
      | 3  | Pràctica       | RS          | pendent    |
      | 4  | Problemes      | RSB         | pendent    |
    When l'estudiant executa "<ordre>"
    Then el sistema mostra les línies corresponents als IDs "<ids>" en aquest ordre
    And quan el resultat és "cap", el sistema mostra "Cap tasca coincideix amb els filtres."

    Examples:
      | ordre                               | ids |
      | list --subject rs                   | 1,3 |
      | list --keyword EXAMEN               | 1,2 |
      | list --subject rs --keyword EXAMEN  | 1   |
      | list --keyword pràc                 | 3   |
      | list --keyword prac                 | cap |
      | list --subject ALT                  | cap |
      | list --keyword Projecte             | cap |

  @GS-16 @RF-20
  Scenario: Filtrar un registre buit
    Given un registre buit
    When l'estudiant executa "list --subject RS"
    Then el sistema mostra "Cap tasca coincideix amb els filtres."

  @GS-17 @RF-21
  Scenario Outline: Rebutjar la combinació de resum i filtre
    Given un registre amb una tasca
    When l'estudiant executa "<ordre>"
    Then el sistema indica que el resum global és incompatible amb els filtres i retorna un codi diferent de zero
    And el registre conserva el seu contingut original

    Examples:
      | ordre                         |
      | list --summary --subject RS   |
      | list --summary --keyword ús   |
```
