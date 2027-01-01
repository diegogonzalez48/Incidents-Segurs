"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def primera_hora():
    d = Dibuix("primera-hora", 420, "La primera hora, en ordre",
        "Apuntar, avisar per telèfon, aïllar de la xarxa, capturar la memòria i decidir. Apagar només si continua destruint dades i no es pot aturar d'una altra manera.")
    d.cadena(104, (("b", "1 · Apunta", "hora i foto"), ("b", "2 · Avisa", "per telèfon"), ("v", "3 · Aïlla", "cable o VLAN"), ("l", "4 · Captura", "memòria"), ("t", "5 · Decideix", "amb els altres")), 74, 28, 772, 20)
    for x, t, c, f, ls in ((28, "Sí", "t", d.be, ("aïllar: la memòria hi continua", "suspendre la màquina virtual", "usar un altre equip per parlar")), (412, "No", "v", d.creu, ("reiniciar o passar l'antivirus", "entrar-hi com a administrador", "escriure-ho al correu compromès"))):
        d.zona(x, 160, 360, 136, t, c)
        for i, l in enumerate(ls): f(x + 30, 206 + i * 32); d.text(x + 52, 211 + i * 32, l, 14, anc="start")
    d.nota(312, "Apagar només si està xifrant fitxers ara mateix i no es pot aturar: cada segon costa dades.", "És una decisió, no un reflex. Apunta que ho has fet i per què.", "Si sospites de més d'una porta, tanca-les totes alhora: tancar-ne una l'avisa.")
    return d


def avisar():
    d = Dibuix("cal-avisar", 430, "Cal avisar o no?",
        "Si no hi ha dades personals afectades, es registra i es miren altres obligacions. Si el risc és improbable, no es notifica però s'escriu per què. Si hi ha risc, 72 hores per avisar l'autoritat. Si el risc és alt, també a les persones.")
    for i, (q, no, s, c) in enumerate((("Hi ha dades personals afectades?", "Registra-ho igualment", "i mira NIS2, ENS i contractes", "g"), ("Hi ha risc per a les persones?", "No es notifica", "però s'escriu per què", "b"), ("El risc és alt?", "N'hi ha prou amb l'autoritat", "explica-ho a dins", "l"))):
        y = (64, 148, 284)[i]; d.caixa(28, y, 330, 52, TEAL_C, TEAL, 9, 1.8); d.text(193, y + 32, q, 15, TEAL, pes=700); d.linia([(362, y + 26), (466, y + 26)], SUAU, 2.8, fletxa=True); d.text(414, y + 18, "improbable" if i == 1 else "no", 13, SUAU, pes=700); d.caixa(470, y + 1, 302, 50, C[c][1], C[c][0], 8, 1.6); d.text(484, y + 22, no, 14, C[c][0], "start", 700); d.text(484, y + 41, s, 13, anc="start")
    d.caixa(28, 226, 330, 40, TARONJA, TARONJA, 9); d.text(193, 251, "Avisa l'autoritat: 72 hores", 15, "#ffffff", pes=700); d.caixa(28, 358, 330, 40, VERMELL, VERMELL, 9); d.text(193, 383, "Avisa també les persones", 15, "#ffffff", pes=700)
    for a, b, t in ((118, 146, "sí"), (202, 224, "sí"), (268, 282, ""), (338, 356, "sí")): d.linia([(80, a), (80, b)], TEAL, 2.8, fletxa=True); d.text(92, (a + b) / 2 + 6, t, 13, TEAL, "start", 700)
    d.text(470, 244, "El rellotge corre des que se'n té", 13, SUAU, "start"); d.text(470, 262, "constància, i el cap de setmana compta.", 13, SUAU, "start"); d.text(470, 372, "RGPD, articles 33 i 34. Ho decideix el responsable;", 13, SUAU, "start"); d.text(470, 390, "tu hi aportes els fets.", 13, SUAU, "start")
    return d


desa(primera_hora, avisar)
