# ABL eMS Home Neustart

Kleine Ergänzung für Home Assistant: ein Knopf, der den Energiemanager **ABL eMS Home** neu startet.

- Voraussetzung: die Integration [ABL eMS Home](https://github.com/TorbenStriegel/eMS-Home-HomeAssistant) ist eingerichtet. Deren Anmeldung wird mitbenutzt, ein eigenes Passwort wird nicht gespeichert.
- Zusätzlich liest die Aktion `ems_home_reboot.read_energy` die im Gerät gespeicherten Zählerstände (nur lesend, nur für Administratoren).
- Der Neustart-Befehl wird genau einmal gesendet und nie automatisch wiederholt.
- Neu gestartet wird der Energiemanager, nicht die Wallbox selbst.

Inoffiziell, keine Verbindung zu ABL. Lizenz: MIT.
