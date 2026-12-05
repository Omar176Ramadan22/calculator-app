# PyInstaller build file. Run: pyinstaller calculator.spec
import sys

a = Analysis(["main.py"])
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    name="Calculator",
    console=False,
)

# On Mac also make a Calculator.app
if sys.platform == "darwin":
    app = BUNDLE(exe, name="Calculator.app")
