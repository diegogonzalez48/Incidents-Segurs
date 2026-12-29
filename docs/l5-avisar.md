# L5 · Avisar

!!! abstract "En 1 minut"
    El rellotge comença quan **en teniu coneixement**, no quan acabeu d'investigar. S'avisa amb el que se sap i es completa després.

## Els terminis

| Norma | Qui | Quan | A qui |
| --- | --- | --- | --- |
| **RGPD, art. 33** | Qualsevol organització responsable de dades personals | **72 hores**, tret que el risc sigui improbable | L'autoritat de protecció de dades |
| **RGPD, art. 34** | La mateixa, si el risc és **alt** | Sense demora indeguda | Les persones afectades |
| **NIS2, art. 23** | Entitats essencials i importants, si l'incident és significatiu | **24 h** alerta, **72 h** notificació, **1 mes** informe final | El CSIRT o l'autoritat competent |
| **ENS** | Sector públic i els seus proveïdors | Segons l'impacte | El CCN-CERT |

!!! warning "NIS2 a Espanya, desembre de 2026"
    La directiva s'havia d'haver incorporat l'octubre de 2024 i **encara no s'ha publicat la llei espanyola**. Els terminis de la taula són els de la directiva. Comprova-ho cada curs. També es discuteix, a escala europea, allargar les 72 h del RGPD: mentre no s'aprovi, són 72.

A Catalunya, l'autoritat per al sector públic és l'**Autoritat Catalana de Protecció de Dades (APDCAT)**; per a una empresa privada, normalment l'**Agència Espanyola (AEPD)**.

## Calcula-ho

```bash
python3 exemples/terminis/terminis.py 2027-02-05T08:52+01:00
```

```text
08/02/2027 08:52  RGPD art. 33: autoritat de protecció de dades (72 h)
06/02/2027 08:52  NIS2 art. 23: alerta primerenca (24 h)
08/02/2027 08:52  NIS2 art. 23: notificació (72 h)
08/03/2027 08:52  NIS2 art. 23: informe final (1 mes després de notificar)
```

El 5 de febrer de 2027 és divendres: les 72 hores **inclouen el cap de setmana**.

## Cal avisar o no?

```text
Hi ha dades personals afectades? ── no ──► Registra-ho i mira NIS2/ENS i contractes
        │ sí
Hi ha risc per a les persones? ─ improbable ─► No es notifica, però S'ESCRIU per què
        │ sí
Notifica a l'autoritat (72 h) ──► Risc ALT? ── sí ──► Avisa també les persones
```

Decideix qui és responsable del tractament, amb el delegat de protecció de dades si n'hi ha. **Tu hi aportes els fets**: quines dades, de quanta gent, si estaven xifrades i què s'ha fet. I cal documentar **totes** les bretxes, també les que no es notifiquen.

Si passes de les 72 hores, notifica igualment i explica el retard.

## Què es diu a la gent

| Bé | Malament |
| --- | --- |
| Què ha passat, en una frase | «Hem patit una incidència tècnica» |
| Quines dades **seves** | «Algunes dades» |
| Què pot fer: canviar la contrasenya, vigilar trucades | «No cal que faci res» |
| Un telèfon amb una persona | Una adreça que no respon |

No prometis el que no saps («no s'ha endut res») ni donis detalls que ajudin l'atacant.

## Qui et pot ajudar

- **017**, la línia d'ajuda en ciberseguretat de l'INCIBE, gratuïta. **INCIBE-CERT** per a empreses.
- **Agència de Ciberseguretat de Catalunya**, sobretot per al sector públic.
- **Mossos d'Esquadra**, per denunciar. Porta-hi la cronologia i les empremtes.

## Comprova què has après

??? question "El divendres a les 8:52 truca la clienta. El dilluns a les 11 encara investigueu. Aneu tard?"
    Sí: el termini s'acabava dilluns a les 8:52. Havíeu de notificar amb el que sabíeu i completar-ho després.

??? question "Ets un proveïdor i allotges les dades d'un client. Qui avisa l'autoritat?"
    El client, que és el responsable. Tu, com a encarregat, l'has d'avisar a ell **sense demora indeguda**. Mira si el contracte fixa un nombre d'hores.
