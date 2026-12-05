# Calculator App

A simple desktop calculator made with Python and PySide6 (the `PySide6-Essentials` package, which is smaller than the full one).

## Run it

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Run the tests

```
pip install pytest
pytest
```

## Build an .exe

```
pip install pyinstaller
pyinstaller calculator.spec
```

The app will be in the `dist` folder.
