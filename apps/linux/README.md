# Rajesh Agent — Linux

CUPS printing for rajeshshop.in on Ubuntu/Debian.

```
python3 rajesh_agent_linux.py            # status: printers, prices
python3 rajesh_agent_linux.py print FILE.pdf
python3 rajesh_agent_linux.py print --colour FILE.pdf
```

Needs: `sudo apt install cups` and the printer added in CUPS.
Config: `~/.config/rajesh-agent/` (never deleted on update).

Honest limits: no SumatraPDF/GDI 4x6 photo path (CUPS driver decides
borderless quality), no AePS fingerprint, no Windows portal automation.
WhatsApp bot runs from the shared Node core with Node >= 18.
