# Keybinding di Hyprland

Riferimento completo dei tasti definiti in `config/hypr/keybinds.lua`. `SUPER` è il tasto Windows.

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

## Sunshine / Moonlight

Servono a portare finestre sul monitor virtuale `HEADLESS` usato dallo streaming (script `~/.local/bin/sunshine-send.sh`).

| Tasti | Azione |
|---|---|
| `SUPER + ALT + H` | Manda la finestra attiva sul monitor virtuale |
| `SUPER + ALT + SHIFT + H` | Scegli una finestra da una lista (wofi) e mandala sul monitor virtuale |
| `SUPER + ALT + B` | Riporta la finestra attiva sul monitor fisico |

## Tasti multimediali

Funzionano anche a schermo bloccato.

| Tasti | Azione |
|---|---|
| Volume su / giù | ±5% (massimo 100%) |
| Muto | Audio on/off |
| Muto microfono | Microfono on/off |
| Luminosità su / giù | ±5% (brightnessctl) |
| Play/Pausa, Avanti, Indietro, Stop | Controllo del player attivo (playerctl) |
