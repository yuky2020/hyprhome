# Keybinding

Riferimento completo dei tasti di Hyprland (definiti in `config/hypr/keybinds.lua`) e del client Moonlight. `SUPER` è il tasto Windows.

- [App](#app)
- [Finestre](#finestre)
- [Workspace](#workspace)
- [Sessione e Noctalia](#sessione-e-noctalia)
- [Screenshot](#screenshot)
- [Sunshine: monitor virtuale](#sunshine-monitor-virtuale)
- [Moonlight (client)](#moonlight-client)
- [Tasti multimediali](#tasti-multimediali)

## App

| Tasti | Azione |
|---|---|
| `SUPER + Invio` | Terminale (ghostty) |
| `SUPER + W` | Browser (Google Chrome) |
| `SUPER + F` | File manager (Nautilus) |
| `SUPER + D` | Launcher di Noctalia |

## Finestre

| Tasti | Azione |
|---|---|
| `SUPER + SHIFT + Q` | Chiudi la finestra |
| `SUPER + V` | Attiva/disattiva la modalità flottante |
| `SUPER + SHIFT + F` | Schermo intero |
| `SUPER + SHIFT + D` | Massimizza (la barra resta visibile) |
| `SUPER + P` | Pseudo-tiling (dwindle) |
| `SUPER + J` | Inverti la direzione dello split (solo dwindle) |
| `SUPER + frecce` | Sposta il focus a sinistra/destra/su/giù |
| `SUPER + clic sinistro` e trascina | Sposta la finestra |
| `SUPER + clic destro` e trascina | Ridimensiona la finestra |

## Workspace

| Tasti | Azione |
|---|---|
| `SUPER + 1..9, 0` | Vai al workspace 1..10 |
| `SUPER + SHIFT + 1..9, 0` | Sposta la finestra al workspace 1..10 |
| `SUPER + rotella` | Workspace successivo/precedente (tra quelli esistenti) |
| `SUPER + S` | Mostra/nascondi lo scratchpad (`special:magic`) |
| `SUPER + SHIFT + S` | Sposta la finestra nello scratchpad |
| `SUPER + SHIFT + J` | Cambia il layout del workspace attivo: master → scrolling → dwindle |

I workspace 1-8 stanno sul monitor principale (XG27UCS), 9-10 sul secondo (BenQ). Con il solo monitor principale collegato, tutti i workspace vanno lì.

Il layout scelto con `SUPER + SHIFT + J` vale solo per quel workspace e si azzera al reload della config (si riparte da master).

## Sessione e Noctalia

| Tasti | Azione |
|---|---|
| `SUPER + L` | Blocca lo schermo |
| `SUPER + ESC` / `SUPER + SHIFT + L` | Menu sessione (spegni, riavvia, logout) |
| `SUPER + M` | Esci da Hyprland (con hyprshutdown, che chiude le app in modo pulito) |
| `SUPER + SHIFT + W` | Selettore sfondi |
| `SUPER + SHIFT + I` | Impostazioni di Noctalia |

## Screenshot

Gli screenshot vanno negli appunti (grimblast).

| Tasti | Azione |
|---|---|
| `Stamp` | Area selezionata |
| `ALT + Stamp` | Finestra attiva |
| `CTRL + Stamp` | Monitor intero |

## Sunshine: monitor virtuale

Servono a portare finestre sul monitor virtuale `HEADLESS` usato dallo streaming (script `~/.local/bin/sunshine-send.sh`).

| Tasti | Azione |
|---|---|
| `SUPER + ALT + H` | Manda la finestra attiva sul monitor virtuale |
| `SUPER + ALT + SHIFT + H` | Scegli una finestra da una lista (wofi) e mandala sul monitor virtuale |
| `SUPER + ALT + B` | Riporta la finestra attiva sul monitor fisico |

## Moonlight (client)

Queste scorciatoie non sono di Hyprland: si usano sul dispositivo da cui guardi lo stream, dentro il client Moonlight.

### Tastiera

| Tasti | Azione |
|---|---|
| `CTRL + ALT + SHIFT + Q` | Chiudi lo stream |
| `CTRL + ALT + SHIFT + Z` | Cattura o rilascia mouse e tastiera |
| `CTRL + ALT + SHIFT + X` | Passa tra finestra e schermo intero |
| `CTRL + ALT + SHIFT + M` | Cambia modalità del mouse (relativo per i giochi / assoluto per il desktop) |
| `CTRL + ALT + SHIFT + S` | Mostra/nascondi le statistiche dello stream |
| `CTRL + ALT + SHIFT + V` | Incolla come testo digitato gli appunti locali |
| `CTRL + ALT + SHIFT + D` | Riduci a icona il client |
| `CTRL + ALT + SHIFT + C` | Mostra/nascondi il cursore locale (modalità mouse da desktop) |
| `CTRL + ALT + SHIFT + L` | Blocca il puntatore dentro l'area video (richiede "Optimize mouse for remote desktop") |

Il gioco resta aperto sul PC quando chiudi lo stream con `Q`.

### Controller

| Tasti | Azione |
|---|---|
| `Start + Select + L1 + R1` | Chiudi lo stream |
| `Start` tenuto premuto | Attiva/disattiva il controller come mouse |

### App dello stream

Si scelgono dalla lista di Moonlight. Ognuna si apre a schermo intero sul monitor virtuale.

| App | Cosa avvia |
|---|---|
| Desktop | Il desktop di Hyprland sul monitor virtuale |
| Low Res Desktop | Voce di default di Sunshine: usa `xrandr`, che su Wayland non ha effetto, quindi oggi equivale a Desktop |
| Steam Big Picture | Steam in modalità Big Picture, da usare con il controller |
| Heroic (console) | Heroic Games Launcher a schermo intero, da usare con il controller |
| ARC Raiders | Il gioco direttamente da Steam |
| The Witcher 3 | Il gioco direttamente da Steam |

Quando chiudi lo stream, Steam Big Picture e Heroic vengono chiusi anche sul PC.

## Tasti multimediali

Funzionano anche a schermo bloccato.

| Tasti | Azione |
|---|---|
| Volume su / giù | ±5% (massimo 100%) |
| Muto | Audio on/off |
| Muto microfono | Microfono on/off |
| Luminosità su / giù | ±5% (brightnessctl) |
| Play/Pausa, Avanti, Indietro, Stop | Controllo del player attivo (playerctl) |
