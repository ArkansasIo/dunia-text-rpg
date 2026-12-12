#!/usr/bin/env python3
"""Dunia terminal interface.

A dependency-free launcher for the original text RPG and the Ashen Realms
browser compendium. Run with: python terminal.py
"""
from __future__ import annotations

import argparse
import os
import platform
import subprocess
import sys
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parent
GAME_ENTRY = ROOT / "init.py"
COMPENDIUM = ROOT / "index.html"
SAVE_FILES = tuple(sorted(ROOT.glob("*.sav")))


class Theme:
    """Small ANSI theme with automatic fallback for non-interactive terminals."""

    enabled = sys.stdout.isatty() and os.getenv("NO_COLOR") is None

    @classmethod
    def paint(cls, value: str, code: str) -> str:
        return f"\033[{code}m{value}\033[0m" if cls.enabled else value

    @classmethod
    def title(cls, value: str) -> str:
        return cls.paint(value, "1;38;5;214")

    @classmethod
    def muted(cls, value: str) -> str:
        return cls.paint(value, "38;5;245")

    @classmethod
    def accent(cls, value: str) -> str:
        return cls.paint(value, "1;38;5;81")

    @classmethod
    def danger(cls, value: str) -> str:
        return cls.paint(value, "1;31")


def clear_screen() -> None:
    if sys.stdout.isatty():
        os.system("cls" if os.name == "nt" else "clear")


def pause() -> None:
    try:
        input("\nPress Enter to return to the terminal menu...")
    except EOFError:
        pass


def banner() -> None:
    print(Theme.title(r"""
╔══════════════════════════════════════════════════════════════╗
║                     D U N I A   T E R M I N A L              ║
║                The World of Dunia • Ashen Realms             ║
╚══════════════════════════════════════════════════════════════╝"""))
    print(Theme.muted(f" Python {platform.python_version()}  |  {platform.system()}  |  {ROOT}"))
    print()


def launch_game() -> None:
    if not GAME_ENTRY.is_file():
        print(Theme.danger("Game entry point init.py was not found."))
        pause()
        return
    print(Theme.accent("Launching the original Dunia text RPG..."))
    print(Theme.muted("The game runs as a separate process. Return here when you exit it.\n"))
    try:
        subprocess.run([sys.executable, str(GAME_ENTRY)], cwd=ROOT, check=False)
    except KeyboardInterrupt:
        print("\nGame interrupted.")
    except OSError as exc:
        print(Theme.danger(f"Could not start the game: {exc}"))
    pause()


def show_saves() -> None:
    saves = sorted(ROOT.glob("*.sav"))
    print(Theme.title(" CHARACTER SAVES "))
    if not saves:
        print("No .sav files found in the project directory.")
    else:
        for save in saves:
            print(f" • {save.stem}")
    pause()


def open_compendium() -> None:
    if not COMPENDIUM.is_file():
        print(Theme.danger("index.html was not found."))
    else:
        print("The Ashen Realms compendium is a browser page.")
        print(f"Open this file in your browser:\n{COMPENDIUM.as_uri()}")
        if sys.platform == "darwin":
            command = ["open", str(COMPENDIUM)]
        elif os.name == "nt":
            command = ["cmd", "/c", "start", "", str(COMPENDIUM)]
        else:
            command = ["xdg-open", str(COMPENDIUM)]
        try:
            subprocess.Popen(command, cwd=ROOT)
            print(Theme.accent("Browser launch requested."))
        except OSError as exc:
            print(Theme.muted(f"Automatic browser launch unavailable: {exc}"))
    pause()


def run_diagnostics() -> None:
    print(Theme.title(" PROJECT DIAGNOSTICS "))
    required = ("init.py", "creation.py", "world.py", "souls-catalog.js", "index.html")
    missing = []
    for name in required:
        exists = (ROOT / name).is_file()
        status = Theme.accent("OK") if exists else Theme.danger("MISSING")
        print(f" {status:>12}  {name}")
        if not exists:
            missing.append(name)

    python_files = sorted(ROOT.glob("*.py"))
    syntax_errors = []
    for path in python_files:
        try:
            source = path.read_bytes()
            compile(source, str(path), "exec")
        except (OSError, SyntaxError, UnicodeError) as exc:
            syntax_errors.append((path.name, str(exc)))

    print(f"\nPython modules checked: {len(python_files)}")
    if syntax_errors:
        print(Theme.danger("Python syntax issues:"))
        for filename, message in syntax_errors:
            print(f" • {filename}: {message}")
    else:
        print(Theme.accent("All root-level Python files passed syntax compilation."))

    if missing:
        print(Theme.muted("Some optional project files are missing; check the repository layout."))
    pause()


def show_help() -> None:
    print(Theme.title(" COMMAND REFERENCE "))
    print("In the original game, commands include:")
    for command, description in (
        ("status / s", "Character stats and equipped gear"),
        ("inventory / bag / b", "View your backpack"),
        ("spellbook / p", "View known spells"),
        ("cast <spell> / 0-9", "Cast a spell or use a hotkey"),
        ("go <place>", "Travel to a known location"),
        ("talk <person>", "Talk to an NPC"),
        ("find / fight / search", "Search for an encounter"),
        ("quest / log / l", "View quest progress"),
        ("talents / n", "View character talents"),
        ("save", "Save the current character"),
        ("tips", "Show a gameplay tip"),
    ):
        print(f"  {Theme.accent(command):<25} {description}")
    print(Theme.muted("\nThe exact commands available depend on the original game implementation."))
    pause()


def menu() -> None:
    actions: dict[str, tuple[str, Callable[[], None]]] = {
        "1": ("Play Dunia (original Python RPG)", launch_game),
        "2": ("Open Ashen Realms compendium", open_compendium),
        "3": ("View local character saves", show_saves),
        "4": ("Run project diagnostics", run_diagnostics),
        "5": ("Gameplay command reference", show_help),
    }
    while True:
        clear_screen()
        banner()
        for key, (label, _) in actions.items():
            print(f"  {Theme.accent(f'[{key}]')} {label}")
        print(f"  {Theme.danger('[0]')} Exit")
        try:
            choice = input("\nDunia > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nFarewell, traveller.")
            return
        if choice in ("0", "q", "quit", "exit"):
            print("Farewell, traveller.")
            return
        action = actions.get(choice)
        if action:
            clear_screen()
            action[1]()
        else:
            print(Theme.danger("Unknown selection. Choose 0–5."))
            pause()


def main() -> int:
    parser = argparse.ArgumentParser(description="Dunia text RPG terminal interface")
    parser.add_argument("--play", action="store_true", help="launch the original game directly")
    parser.add_argument("--diagnostics", action="store_true", help="check project files and Python syntax")
    args = parser.parse_args()
    if args.play:
        launch_game()
    elif args.diagnostics:
        run_diagnostics()
    else:
        menu()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
