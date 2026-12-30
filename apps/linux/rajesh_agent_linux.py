#!/usr/bin/env python3
"""Rajesh Agent for Linux (rajeshshop.in) - English owner UI.

Same shop core as Windows/Android (see ../../core/agent-core.js rules,
mirrored in PRICES below). Printing goes through CUPS (lp/lpstat).

Honest limits vs Windows Agent:
- No SumatraPDF/GDI photo path: PDF/photo printing uses CUPS drivers,
  so 4x6 borderless quality depends on the printer's Linux driver.
- No AePS fingerprint / Windows-only portal automation.
- WhatsApp bot: run the shared Node core (apps/windows/wa-baileys.js)
  with Node >=18; this launcher only handles printing + status.
Config lives in ~/.config/rajesh-agent/ and is never deleted on update.
"""
import json
import os
import shutil
import subprocess
import sys

APP_VERSION = "0.1.0"
PRICES = {"a4_bw": 5, "a4_colour": 10, "photo_4x6": 30, "a4_photo": 50}
CONFIG_DIR = os.path.expanduser("~/.config/rajesh-agent")


def cups_available():
    return bool(shutil.which("lp") and shutil.which("lpstat"))


def list_printers():
    if not cups_available():
        return []
    r = subprocess.run(["lpstat", "-p"], capture_output=True, text=True, timeout=10)
    printers = []
    for line in r.stdout.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[0] == "printer":
            printers.append(parts[1])
    return printers


def print_file(path, printer=None, copies=1, colour=False):
    if not cups_available():
        raise RuntimeError("CUPS not found: install cups (sudo apt install cups)")
    if not os.path.isfile(path):
        raise FileNotFoundError(path)
    cmd = ["lp", "-n", str(max(1, int(copies)))]
    if printer:
        cmd += ["-d", printer]
    cmd += ["-o", "ColorModel=RGB" if colour else "ColorModel=Gray"]
    cmd.append(path)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError("lp failed: " + (r.stderr or r.stdout).strip())
    return r.stdout.strip()


def status():
    return {
        "app": "Rajesh Agent (Linux)",
        "version": APP_VERSION,
        "cups": cups_available(),
        "printers": list_printers(),
        "prices": PRICES,
        "config_dir": CONFIG_DIR,
    }


def main(argv):
    if len(argv) > 1 and argv[1] == "print":
        colour = "--colour" in argv
        files = [a for a in argv[2:] if not a.startswith("--")]
        if not files:
            print("usage: rajesh-agent print [--colour] FILE...")
            return 2
        for f in files:
            print(print_file(f, colour=colour))
        return 0
    print(json.dumps(status(), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
