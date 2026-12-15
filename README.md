# wow

Checklist di quest per WoW Forever, divise per zona e ordinate per livello.

## Struttura

- `data/` — un file JSON per zona o dungeon, con quest, livelli, fonte e stato dei dati.
- `scripts/generate_checklist.py` — genera le checklist Markdown da `data/`. Usa solo la libreria standard.
- `checklist/` — output generato. Non modificarlo a mano: cambia `data/` e rigenera.

## Uso

```bash
python3 scripts/generate_checklist.py
```

## Stato dei dati

Ogni file in `data/` dichiara la propria fonte e lo stato:

- **verificato da una fonte**: quest presa da una singola guida o database.
- **parziale**: lista incompleta o da completare.

Il campo `level` è il livello della quest. Per le quest del dungeon Armory, la fonte fornisce solo il livello minimo, quindi `level` e `requires` coincidono.
