# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The program talks to an editor, with ``--stdio`` and without it.

Many language clients always pass ``--stdio``. The server used to end with
"unrecognized arguments" before the first message.
"""

from __future__ import annotations

import json
import subprocess
import sys

import pytest


def _message(content: dict[str, object]) -> bytes:
    body = json.dumps({"jsonrpc": "2.0", **content}).encode()
    return b"Content-Length: %d\r\n\r\n%s" % (len(body), body)


SESSION = b"".join(
    (
        _message(
            {
                "id": 1,
                "method": "initialize",
                "params": {
                    "processId": None,
                    "rootUri": None,
                    "capabilities": {},
                },
            }
        ),
        _message({"method": "initialized", "params": {}}),
        _message({"id": 2, "method": "shutdown"}),
        _message({"method": "exit"}),
    )
)


@pytest.mark.parametrize(
    "options", [[], ["--stdio"], ["--stdio", "--log-level", "ERROR"]]
)
def test_the_server_answers_an_editor_over_stdio(options: list[str]) -> None:
    result = subprocess.run(
        [sys.executable, "-m", "camt053_lsp.server", *options],
        input=SESSION,
        capture_output=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr.decode()
    assert b"camt053-lsp" in result.stdout
    assert b"completionProvider" in result.stdout
