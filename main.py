# NOTE: Keep it working & simple

import sys
import argparse

parser = argparse.ArgumentParser(
    prog= "OGit",
    description= "Toy Version Control System"
)

subparser = parser.add_subparsers(
    dest= "command",
    required= True
)

def main(argv=sys.argv[1:]):
    args = argparser.parse_args(argv)
    match args.command:
        case "add"          : ogit_add(args)
        case "cat-file"     : ogit_cat_file(args)
        case "check-ignore" : ogit_check_ignore(args)
        case "checkout"     : ogit_checkout(args)
        case "commit"       : ogit_commit(args)
        case "hash-object"  : ogit_hash_object(args)
        case "init"         : ogit_init(args)
        case "log"          : ogit_log(args)
        case "ls-files"     : ogit_ls_files(args)
        case "ls-tree"      : ogit_ls_tree(args)
        case "rev-parse"    : ogit_rev_parse(args)
        case "rm"           : ogit_rm(args)
        case "show-ref"     : ogit_show_ref(args)
        case "status"       : ogit_status(args)
        case "tag"          : ogit_tag(args)
        case _              : print("Bad command.")
