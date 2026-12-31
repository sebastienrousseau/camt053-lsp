# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""What the manual pages say that the parsers do not know.

``scripts/gen_cli_docs.py`` puts this beside the options and commands it
reads from each program's own parser. Every example here has been run.
"""

from __future__ import annotations

from dataclasses import dataclass

Terms = tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Page:
    """The hand-written part of one program's manual page."""

    program: str
    summary: str
    parser: str
    description: tuple[str, ...]
    exit_status: Terms
    examples: Terms
    see_also: tuple[str, ...]
    environment: Terms = ()
    files: Terms = ()


REPOSITORY = "https://github.com/sebastienrousseau/camt053-lsp"

PAGES = (
    Page(
        program="camt053-lsp",
        summary="language server for camt053 reversing-entry data files",
        parser="camt053_lsp._cli:build_parser",
        description=(
            "camt053-lsp is a Language Server Protocol server. An editor "
            "starts it and speaks to it on the standard input and output; "
            "nobody types to it by hand. It reads the JSON records from "
            "which camt053 writes reversing entries, and gives the editor "
            "diagnostics, completion, hover text, quick fixes, document "
            "symbols and formatting.",
            "It uses no network. It ends when the editor closes the "
            "connection.",
        ),
        exit_status=(
            ("0", "The server ended, or printed its help or version."),
            ("2", "The options are wrong."),
        ),
        examples=(
            (
                "Start the server from Neovim 0.11 or later:",
                'vim.lsp.config["camt053"] = {\n'
                '  cmd = { "camt053-lsp" },\n'
                '  filetypes = { "json" },\n'
                "}\n"
                'vim.lsp.enable("camt053")',
            ),
            (
                "Have the server write more to the standard error, to find "
                "a fault:",
                "camt053-lsp --log-level DEBUG",
            ),
            ("Check which version is installed:", "camt053-lsp --version"),
        ),
        see_also=(
            "The core library and its command: camt053(1)",
            "https://github.com/sebastienrousseau/camt053-lsp",
        ),
    ),
)
