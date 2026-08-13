#!/usr/bin/python3
from __future__ import annotations

import argparse
import os
import sys
import typing

LANG = "C.UTF-8"
TZ = "Asia/Singapore"

HOME = os.path.expanduser("~")
ZONE = os.environ.get("ZONE", "")

if not ZONE:
    sys.exit("fatal: environment variable ZONE is required")

if not os.path.isdir(ZONE):
    sys.exit(f"fatal: not a folder: {ZONE}")

ZONE = os.path.abspath(ZONE)


class Arguments(argparse.Namespace):
    command: str
    handler: Handler


class Handler(typing.Protocol):
    def __call__(self, arguments: Arguments, /) -> None: ...


def shell(_: Arguments) -> None:
    remains = ("COLORTERM", "LOGNAME", "SSH_AUTH_SOCK", "TERM", "TMUX", "TMUX_PANE", "USER")

    default = {"HOME": HOME, "LANG": LANG, "TZ": TZ, "ZONE": ZONE}

    envvars = {name: os.environ[name] for name in remains if name in os.environ}
    envvars.update(default)

    command = "/usr/bin/bash"
    runcoms = f"{ZONE}/.bashrc"

    options = ["--init-file", runcoms] if os.path.isfile(runcoms) else ["--norc"]

    os.chdir(ZONE)
    os.execve(command, [command, *options], envvars)


if __name__ == "__main__":
    mainparser = argparse.ArgumentParser(prog="zone")
    subparsers = mainparser.add_subparsers(dest="command", required=True)

    commands = {"shell": subparsers.add_parser("shell", help="start a workspace shell")}

    commands["shell"].set_defaults(handler=shell)

    arguments = mainparser.parse_args(namespace=Arguments())
    arguments.handler(arguments)
