$ErrorActionPreference = "Stop"

if (Get-Command py -ErrorAction SilentlyContinue) {
    $Python = "py"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $Python = "python"
} else {
    throw "Python was not found. Install Python 3.10–3.14 first."
}

& $Python -m pip install -e ".[dev]"
& $Python -m ruff check .
& $Python -m pytest
