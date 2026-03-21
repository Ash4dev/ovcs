"""
File: init.py
Author: Ashutosh Panigrahy
Created: 2026-03-03
Description:
NOTE: keep it working & simple
"""

from ovcs.utils.repo import VersionControlRepo

def register(subparsers):
    # add another parser alongside the subparser
    parser = subparsers.add_parser(
        "init",
        help="Initialize a new, empty repository."
    )

    parser.add_argument(
        "path",
        metavar="directory",
        nargs="?",
        default=".",
        help="Where to create the repository."
    )

    parser.set_defaults(func=cmd_init)


def cmd_init(args):
    print(f"Initializing repo at {args.path}")
    vcs_obj = VersionControlRepo(args.path, force=True)
