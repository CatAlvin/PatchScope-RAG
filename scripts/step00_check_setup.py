from pathlib import Path
import sys

from patchscope import __version__


ROOT = Path(__file__).resolve().parents[1]

for directory in (
    ROOT / "data",
    ROOT / "outputs",
    ROOT / "workspace" / "repos",
    ROOT / "workspace" / "cache",
):
    directory.mkdir(parents=True, exist_ok=True)

print(f"PatchScope-RAG version: {__version__}")
print(f"Python version: {sys.version.split()[0]}")
print(f"Project root: {ROOT}")
print("Lightweight project setup is ready.")
