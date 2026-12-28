# Python Autotyper Basic

A small Python utility that types the lines in `input.txt` into the currently focused application using PyAutoGUI.

## What it does

- Waits 4 seconds after launch so you can focus the target application.
- Reads `input.txt` one line at a time.
- Waits 0.5 seconds between lines and types each line with a 0.3-second character interval.
- Removes leading whitespace from each line before typing.

## Project structure

```text
python-autotyper-basic/
|-- Typer.py          # Autotyping script
|-- input.txt         # Text to type
|-- requirements.txt  # Python dependencies
|-- README.md         # Project documentation
\-- .gitignore        # Generated and local files to exclude
```

## Requirements

- Python 3
- A desktop session with a keyboard and an application ready to receive input

## Setup

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### macOS or Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Use

1. Edit `input.txt` with the text you want typed.
2. Run the script:

   ```powershell
   python Typer.py
   ```

3. During the 4-second delay, focus the application and text field where the content should be entered.

Review the input and target carefully before running. The script sends keystrokes to whichever application is focused; do not use it to enter passwords or other sensitive information.
