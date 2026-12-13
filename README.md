# Dunia: Text RPG

A Python text RPG inspired by early 2000s MMORPGs. The original game features turn-based combat, spell casting, equipment tiers, quests, NPC conversations, zone encounters, class talents, races, spells, companions and pets.

## Ashen Realms content expansion

The repository now includes an original dark-fantasy Soulslike compendium for the Dunia setting. It adds searchable content for:

- Character origins, classes, titles and equipment ranks
- Weapons, armor sets, shields, talismans, spells and combat skills
- Field, dungeon, legacy, raid, world, arc and final bosses
- Multi-stage arc-boss storylines and objectives
- Regions, enemy families, dungeons, crafting materials, relics, spirit summons and endings

The GitHub Pages site uses a retro Python/DOS-inspired green-screen interface. The compendium is served from `index.html`, the browser RPG terminal is at `terminal.html`, and the shared content database is `souls-catalog.js`. The interface uses browser JavaScript for static hosting; the original Python game remains separate. These are original Dunia names and lore inspired by the broad dark-fantasy action-RPG genre, not a reproduction of another game's full catalog.

## Original Python game

The original gameplay remains in the Python source files. GitHub Pages serves static files only; it does not execute the Python game. See the source modules for the original game implementation.

## Python terminal interface

Launch the interactive terminal menu from the repository directory:

```bash
python terminal.py
```

The menu can launch the original Python RPG, open the Ashen Realms browser compendium, list local character save files, show the gameplay command reference, and run basic project diagnostics. It uses only the Python standard library and works on Windows, macOS, and Linux.

Direct launch and diagnostics are also available:

```bash
python terminal.py --play
python terminal.py --diagnostics
```

Character save files are local files in the project directory. Back them up before moving or deleting the repository.
