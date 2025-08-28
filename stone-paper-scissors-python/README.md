# Stone · Paper · Scissors — Python

A clean, beginner‑friendly Python game with both **GUI (Tkinter)** and **CLI** modes.

## Features
- GUI app with buttons, score, round history, and reset.
- CLI mode for quick play in the terminal.
- Simple, well‑commented code.
- Packaged project structure, ready to build an executable with PyInstaller.
- No external dependencies for the GUI/CLI (Tkinter is included with most Python installs).

---

## Run Locally

### 1) Requirements
- Python 3.8+
- (Optional) `pip` for installing PyInstaller if you want to build an executable

### 2) Create & activate a virtual environment (recommended)
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

### 3) Run the GUI
```bash
python src/gui_tk.py
```

### 4) Run the CLI
```bash
python src/cli.py
```

---

## Build an Executable (Optional)

### With PyInstaller
Install PyInstaller:
```bash
pip install pyinstaller
```

**GUI executable** (no console window):
```bash
pyinstaller --onefile --windowed --name "StonePaperScissors" src/gui_tk.py
```

**CLI executable**:
```bash
pyinstaller --onefile --name "StonePaperScissorsCLI" src/cli.py
```

Your executables will appear in the `dist/` folder.

### Create a Double‑Clickable App (Windows)
- Build using the GUI command above.
- Distribute `dist/StonePaperScissors.exe` to your users.

### Create a Double‑Clickable App (macOS)
- Build using the GUI command above (generates a binary).
- To make an `.app`, you can use `--windowed` (already used) or wrap with a lightweight app bundle tool. Gatekeeper signing/notarization is optional for personal use.

> If Tkinter is missing on Linux, install your distro’s Tk dev packages (e.g., `sudo apt-get install python3-tk`).

---

## Project Structure
```
stone-paper-scissors-python/
├─ src/
│  ├─ gui_tk.py        # Tkinter GUI game
│  ├─ cli.py           # Terminal game
│  ├─ game.py          # Shared game logic
│  └─ __init__.py
├─ tests/
│  └─ test_game.py     # Tiny unit tests for game logic
├─ requirements.txt    # (empty on purpose — no third-party deps)
├─ LICENSE
└─ README.md
```

---

## Deploy on the Web (Optional, Streamlit)
If you want a quick web version on Streamlit Cloud:

1. Add streamlit to requirements:
   ```bash
   echo streamlit >> requirements.txt
   ```
2. Create `src/app_streamlit.py` with a simple UI (you can adapt from `gui_tk.py`).
3. Push the repository to GitHub.
4. Create a new Streamlit Cloud app pointing to `src/app_streamlit.py`.

A minimal example is already included for you at `src/app_streamlit.py`. Run it locally:
```bash
pip install -r requirements.txt
streamlit run src/app_streamlit.py
```

Enjoy! 🎮
