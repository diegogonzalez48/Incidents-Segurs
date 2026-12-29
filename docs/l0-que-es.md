# L0 · Què és un incident

!!! abstract "En 1 minut"
    No tot el que sona és un incident. Classificar bé evita dues coses dolentes: córrer per no res i no córrer quan toca.

## Tres paraules

| Paraula | Què vol dir | Exemple |
| --- | --- | --- |
| **Esdeveniment** | Ha passat alguna cosa, bona o dolenta | Un inici de sessió |
| **Incident** | Ha afectat, o pot afectar de debò, la confidencialitat, la integritat o la disponibilitat | Algú entra amb la contrasenya d'un altre |
| **Bretxa de dades personals** | Un incident que afecta dades de persones: es perden, canvien o les veu qui no hauria | S'emporten la llista de clients |

Tota bretxa és un incident. No tot incident és una bretxa. La diferència importa perquè la bretxa té **terminis legals** ([L5](l5-avisar.md)).

!!! tip "També és una bretxa…"
    …enviar un correu amb totes les adreces a la vista, perdre un USB sense xifrar o quedar-se sense les dades perquè no hi ha còpia. No cal cap atacant.

## Com de greu és

Tres preguntes, i mana la pitjor resposta:

| | Baix | Mitjà | Alt |
| --- | --- | --- | --- |
| **Què ha deixat de funcionar?** | Un equip | Un servei | L'empresa |
| **Quines dades hi ha pel mig?** | Públiques | Internes | De persones, o secretes |
| **Encara passa?** | No | No ho sabem | Sí |

«No ho sabem» mai no és «baix». És el que et trobaràs la primera hora.

## El cicle

El NIST va canviar el model el 2025 (SP 800-61, revisió 3). El vell era una roda de quatre fases. El nou el lliga a les sis funcions del marc CSF 2.0:

- **Governar, identificar i protegir**: la preparació, que es fa cada dia.
- **Detectar, respondre i recuperar**: l'incident.
- **Millorar**: el que aprens torna a la preparació.

Trobaràs les fases antigues (contenir, eradicar, recuperar) a molts documents i ofertes. Continuen servint per ordenar la feina, i aquest curs les fa servir.

## Comprova què has après

??? question "Cinc-cents intents de contrasenya fallits contra el servidor. És un incident?"
    De moment, un esdeveniment: internet ho fa cada dia. Passa a incident si **un** ha funcionat. Per això la pregunta útil no és «quants n'han fallat», sinó «n'hi ha cap d'acceptat des de la mateixa adreça?».

??? question "Un portàtil robat amb el disc xifrat i la sessió tancada és una bretxa?"
    S'ha de documentar igualment. Si el xifratge és bo i la clau no anava amb el portàtil, el risc per a les persones és baix i pot ser que no calgui notificar-ho. La decisió i el perquè s'escriuen.

## Repte

Busca tres notícies d'incidents d'aquest any. Per a cadascuna: era una bretxa? Quina de les tres preguntes la feia greu?
