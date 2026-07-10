from patchscope_rag import __version__
from patchscope_rag.cli import main


def test_version_is_defined() -> None:
    assert __version__ == "0.1.0"


def test_hello_command(capsys) -> None:
    exit_code = main(["hello"])
    captured = capsys.readouterr()

    assert exit_code == 0
    assert "PatchScope-RAG scaffold is ready." in captured.out
