# Personal Battery Monitor 🔋

I made this simply to notify me of the charging limits, since my win laptop doesn't have bios level battery controls. It
has an exe file to run it in the background.

Simple Python script to:
- Notify at 35% → Plug in
- Notify at 85% → Unplug

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pyinstaller --onefile --noconsole battery-monitor.py
.\dist\battery-monitor.exe
```
