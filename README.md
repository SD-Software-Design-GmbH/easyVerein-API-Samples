# easyVerein API-Samples

Beispiele für die [REST-API von easyVerein](https://docs.easyverein.com/api/), zum Ausprobieren und als Vorlage für eigene Integrationen. Neue Integrationen nehmen Version 3.0, für bestehende gibt es auch Beispiele für [Version 2.0](#version-20).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## Loslegen

1. In easyVerein unter [Einstellungen → API](https://easyverein.com/app/settings/easyVereinApi/) einen eigenen API-Schlüssel für die Beispiele erzeugen.
2. Den Schlüssel als Umgebungsvariable setzen:

   ```bash
   export EASYVEREIN_API_KEY="..."
   ```

3. Ein Beispiel starten, mit Python 3.9 oder neuer:

   ```bash
   cd Python3/API_v3_0
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   python request_users.py
   ```

Die Beispiele arbeiten mit den echten Daten des Vereins, zu dem der Schlüssel gehört. Zum Ausprobieren eignet sich ein Testverein.

## Python, Version 3.0

Jedes Beispiel erklärt am Anfang, was passiert, und verlinkt die passende Stelle der Dokumentation. Die Werte zum Anpassen stehen ganz unten in der Datei. Gemeinsame Funktionen liegen in [`api.py`](Python3/API_v3_0/api.py): Sie laden alle Seiten einer Liste, warten bei zu vielen Anfragen und machen aus Fehlern der API einen `ApiError`.

| Beispiel | Was es zeigt |
|---|---|
| [`request_users.py`](Python3/API_v3_0/request_users.py) | alle aktiven Mitglieder über alle Seiten laden |
| [`request_contact_details.py`](Python3/API_v3_0/request_contact_details.py) | Kontakte nach Name suchen |
| [`request_nested.py`](Python3/API_v3_0/request_nested.py) | Kontakt, Gruppen und eigene Felder in einer Anfrage laden |
| [`create_new_user.py`](Python3/API_v3_0/create_new_user.py) | Kontakt und Mitglied anlegen |
| [`accept_applications.py`](Python3/API_v3_0/accept_applications.py) | offene Mitgliedsanträge annehmen |
| [`edit_a_user.py`](Python3/API_v3_0/edit_a_user.py) | Eintritts- und Austrittsdatum ändern |
| [`edit_contact_details.py`](Python3/API_v3_0/edit_contact_details.py) | Adresse eines Mitglieds ändern |
| [`add_to_group.py`](Python3/API_v3_0/add_to_group.py) | Mitglied in eine Gruppe aufnehmen |
| [`use_bulk_create_for_custom_fields.py`](Python3/API_v3_0/use_bulk_create_for_custom_fields.py) | ein eigenes Feld für mehrere Mitglieder in einer Anfrage setzen |
| [`delete_a_user.py`](Python3/API_v3_0/delete_a_user.py) | Mitglied löschen und aus dem Papierkorb zurückholen |
| [`create_invoice_with_attachment.py`](Python3/API_v3_0/create_invoice_with_attachment.py) | Rechnung mit Positionen und PDF als Entwurf anlegen |
| [`export_bookings.py`](Python3/API_v3_0/export_bookings.py) | Buchungen eines Jahres als CSV speichern |
| [`patch_file.py`](Python3/API_v3_0/patch_file.py) | Profilbild hochladen |
| [`request_picture.py`](Python3/API_v3_0/request_picture.py) | Profilbild herunterladen |
| [`sync_changes.py`](Python3/API_v3_0/sync_changes.py) | nur abholen, was sich seit dem letzten Mal geändert hat |
| [`refresh_token.py`](Python3/API_v3_0/refresh_token.py) | API-Schlüssel erneuern |

## JavaScript, PHP und Bash

Mitglieder laden, Mitglied anlegen, Profilbild hochladen und Schlüssel erneuern gibt es auch in anderen Sprachen:

| Sprache | Voraussetzung |
|---|---|
| [JavaScript](JavaScript) | Node.js 20 |
| [PHP](PHP) | PHP 8.2 mit curl |
| [Bash](Bash) | curl 7.76 und jq |

Die JavaScript-Beispiele laufen auf dem Server. In einer Webseite hätte jeder Besucher Zugriff auf den Schlüssel.

## Schlüssel erneuern

Ein API-Schlüssel gilt 30 Tage und lässt sich ab Tag 15 erneuern. Der alte Schlüssel ist danach **sofort ungültig**, auch in allen anderen Programmen, die ihn verwenden. Deshalb braucht jede Integration einen eigenen Schlüssel.

Für den Dauerbetrieb legst du den Schlüssel in eine Datei `easyverein.key`, die kein Webserver ausliefert, und startest einmal am Tag das Beispiel `refresh_token`. Es schreibt den neuen Schlüssel in dieselbe Datei. Vor jedem Programm liest du ihn von dort:

```bash
export EASYVEREIN_API_KEY="$(cat easyverein.key)"
```

## Version 2.0

Version 2.0 bekommt nur noch Fehlerbehebungen und wird [abgeschaltet](https://docs.easyverein.com/api/versions). Die Python-Beispiele in [`Python3/API_v2_0`](Python3/API_v2_0) funktionieren wie die für Version 3.0, mit diesen Unterschieden:

- Feldnamen sind in camelCase, zum Beispiel `membershipNumber` statt `membership_number`.
- [`use_bulk_create_for_custom_fields.py`](Python3/API_v2_0/use_bulk_create_for_custom_fields.py) setzt mehrere eigene Felder eines Mitglieds, weil Version 2.0 sie je Mitglied verwaltet.
- `accept_applications.py`, `add_to_group.py`, `export_bookings.py` und `sync_changes.py` gibt es nur für Version 3.0.

Was sich beim Umstieg ändert, steht unter [Migration von v2.0 auf v3.0](https://docs.easyverein.com/api/migration-v3).

---

[easyVerein](https://easyverein.com) ist ein Produkt der [SD Software-Design GmbH](https://software-design.de) · [MIT-Lizenz](LICENSE)
