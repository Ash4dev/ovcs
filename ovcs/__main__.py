"""
File: ovcs_init.py
Author: Ashutosh Panigrahy
Created: 2026-02-24
Description:
NOTE: keep it working & simple
"""

import sys
from ovcs.cli import build_parser

from ovcs.commands import init

def main(argv=None):
    # generates each time the command is run
    parser, subparsers = build_parser()

    # Register commands
    init.register(subparsers)

    args = parser.parse_args(argv)

    args.func(args)

if __name__ == "__main__":
    main(sys.argv[1:])
