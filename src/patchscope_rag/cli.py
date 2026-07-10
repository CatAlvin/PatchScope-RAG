"""Command-line entry point for the project scaffold."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from patchscope_rag import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="patchscope",
        description="PatchScope-RAG command-line interface",
    )
    parser.add_argument("--version", action="version", version=__version__)

    subparsers = parser.add_subparsers(dest="command")
    subparsers.add_parser("hello", help="Verify that the package is installed correctly")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "hello":
        print("PatchScope-RAG scaffold is ready.")
        return 0

    parser.print_help()
    return 0
