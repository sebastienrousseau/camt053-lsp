# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The command line of ``camt053-lsp``.

The server parses with ``build_parser``, and ``make man`` generates the
manual page from it, so the page cannot differ from the program.
"""

from __future__ import annotations

import argparse

from . import __version__


def build_parser() -> argparse.ArgumentParser:
    """Build the parser of ``camt053-lsp``."""
    parser = argparse.ArgumentParser(
        prog="camt053-lsp",
        description=(
            "Language Server Protocol server for camt053 reversing-entry "
            "data files. With no arguments, serves LSP over stdio."
        ),
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"camt053-lsp {__version__}",
    )
    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        default="WARNING",
        help="Set the logging level (default: WARNING). Logs go to stderr.",
    )
    parser.add_argument(
        "--stdio",
        action="store_true",
        help="Serve LSP over stdio. This is the default; many editors pass it.",
    )
    return parser
