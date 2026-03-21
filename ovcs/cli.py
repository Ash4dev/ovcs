"""
File: cli.py
Author: Ashutosh Panigrahy
Created: 2026-03-03
Description:
NOTE: keep it working & simple
"""

import argparse

def build_parser():
    parser = argparse.ArgumentParser(
        prog="ovcs",
        description="Toy Version Control System"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    return parser, subparsers
