# App Legal Risk Check

[English](README.md) · [Anleitung](SKILL.md) · [Rechtsquellen](references/german-law.md) · [Datenschutz](references/privacy.md) · [Lizenz](LICENSE)

Der Skill prüft Websites und Apps anhand ihrer tatsächlichen Funktionen, Inhalte, Datenflüsse, Zugriffsrechte und Betriebsumgebung. Er erstellt und integriert die erforderlichen Rechtstexte und Bedienelemente im Projekt und prüft das Ergebnis. Der Schwerpunkt liegt auf Deutschland und der EU. Die sechs ursprünglichen Prüffelder bleiben erhalten.

## Aufruf

**Nur prüfen**

> Nutze $app-legal-risk-check für dieses Projekt. Prüfe aktuelle Primärquellen und die tatsächlichen Datenflüsse. Ändere keine Dateien. Zeige Belege und offene Fragen.

**Umsetzen und testen**

> Nutze $app-legal-risk-check und erstelle alle einschlägigen Rechtstexte und Funktionen auf Deutsch und Englisch. Integriere sie in die bestehenden Seiten, prüfe sie mit Testdaten und veröffentliche nichts.

Zielmärkte, Betriebsumgebung und freigegebene Betreiberangaben helfen bei der Prüfung. Fehlende Angaben bleiben offen. Unvollständige Texte gehören in einen privaten Entwurf. Die Beurteilung schwieriger Einzelfragen erfordert qualifizierte rechtliche Prüfung.

Für jeden offenen Punkt nennt der Skill eine [konkrete Empfehlung](references/remedies.md) mit Begründung, Umsetzung, Zuständigkeit, sicherer Zwischenlösung und überprüfbarem Ziel. Das gilt auch bei einer reinen Prüfung ohne Änderungen. Das lokale Prüfprogramm gibt zusätzlich Hinweise zur Fehlerbehebung aus, ohne eingegebene Werte anzuzeigen.

## Was dieser Fork ergänzt

- [Bestandsaufnahme](references/inventory.md) von Funktionen, Datenzugriffen und Dienstleistern bis zur Löschung.
- 18 Ausgangsfragen und [projektbezogene Rechtstexte](references/pages.md) wie Impressum, Datenschutzerklärung und gegebenenfalls Widerrufsinformationen.
- Abgleich von Quellcode, Konfiguration und tatsächlichem Verhalten. Fehlt etwa die Anschrift, empfiehlt der Skill, die Angabe bestätigen zu lassen, Platzhalter im Produktionsbuild abzuweisen und alle Sprachfassungen zu testen.

## Installation aus diesem Fork

Für eine neue lokale Installation im Standardverzeichnis von Codex unter macOS oder Linux folgendes Kommando ausführen. Bei einer bestehenden Installation zuerst eigene Änderungen sichern und nur eine Kopie aktiv lassen.

```sh
git clone https://github.com/RNT56/app-legal-risk-check.git "$HOME/.codex/skills/app-legal-risk-check"
```

Starte Codex neu und rufe `$app-legal-risk-check` auf.

## Lokale Tests

Die Hilfsprogramme benötigen Python ab Version 3.10 und verwenden nur die Standardbibliothek. Sie senden keine Daten. Führe die Tests im Skill-Verzeichnis aus. Ersetze `BUILD_KENNUNG` durch die Kennung des geprüften Builds. `--init` schreibt eine leere Vorlage auf die Standardausgabe. Speichere sie außerhalb des Repositorys und ergänze die Nachweise vor der Prüfung.

    python3 -B scripts/test_check_release.py
    python3 scripts/check_release.py --init --revision BUILD_KENNUNG
    python3 scripts/check_release.py /privater/pfad/review.json --revision BUILD_KENNUNG

Die [Prüfanleitung](references/verification.md) beschreibt den privaten Nachweis. Das Programm prüft dessen Struktur und Widersprüche. Es ersetzt weder die Prüfung des tatsächlich ausgelieferten Produkts noch die rechtliche Einzelfallprüfung. Eine rechtliche Garantie ist damit nicht verbunden.

Grundlage ist [MartinGeltl21/app-legal-risk-check](https://github.com/MartinGeltl21/app-legal-risk-check). Die ursprüngliche MIT-Lizenz bleibt erhalten.
