# Incidents segurs

Són les 8:52. Una clienta truca: ha rebut un correu amb les seves dades, i només les teniu vosaltres. Què fas primer? I què **no** has de fer? CFGS ASIX, perfil professional en ciberseguretat. Curs 2026-27.

!!! abstract "En 1 minut"
    Altres cursos ensenyen a protegir. Aquest comença quan **ja ha passat**: frenar l'atac sense destruir les proves, saber què han fet, avisar qui toca dins del termini i tornar a la feina sense deixar la porta oberta.

## Ruta d'aprenentatge

| Bloc | Lliçó | Aprendràs a… | Temps |
| --- | --- | --- | --- |
| 1 · Abans | [L0 · Què és un incident](l0-que-es.md) | Distingir un avís, un incident i una bretxa de dades | 45 min |
| | [L1 · Preparar-se](l1-preparar.md) | Decidir avui qui mana aquell dia | 60 min |
| 2 · Durant | [L2 · La primera hora](l2-primera-hora.md) | Contenir sense espatllar-ho | 75 min |
| | [L3 · Guardar proves](l3-proves.md) | Recollir en l'ordre correcte i demostrar que ningú ho ha tocat | 90 min |
| | [L4 · Reconstruir els fets](l4-cronologia.md) | Ajuntar registres d'hores diferents | 75 min |
| | [L5 · Avisar](l5-avisar.md) | Saber a qui, quan i què dir | 75 min |
| 3 · Després | [L6 · Treure'l i tornar](l6-tornar.md) | Fer-lo fora del tot i restaurar | 60 min |
| | [L7 · Informe i lliçons](l7-informe.md) | Explicar-ho i que no torni a passar | 60 min |
| 4 · Laboratoris | [Lab 1 · La trucada de les 8:52](labs/lab1.md) | Investigar un servidor compromès | 2 h |
| | [Lab 2 · Divendres a les 18.40](labs/lab2.md) | Prendre decisions en grup sota pressió | 90 min |

Unes **12 hores**. Curs curt, de 6 hores: L2, L3, L4 i lab 1.

## Què necessites

Un Linux amb Python 3.9 o posterior. Tot es pot fer en un sol equip i **sense atacar res**: els registres del lab 1 els genera un guió. Per practicar el recull de la L3, fes servir una màquina virtual.

```bash
git clone https://github.com/diegogonzalez48/Incidents-Segurs
cd Incidents-Segurs
```

!!! warning "Això és material de classe"
    La part legal és orientativa i no substitueix l'assessorament jurídic. En un cas real que pugui acabar en denúncia, parla amb un perit abans de tocar l'equip.

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Els casos, noms i registres són inventats.
