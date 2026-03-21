"""
File: repo.py
Author: Ashutosh Panigrahy
Created: 2026-03-03
Description:
NOTE: keep it working & simple
"""

import os
import configparser

class VersionControlRepo():
    """
    Qualifies a repository for version control.
    Does NOT modify user tree in ANY way, whatsoever.
    Any operation if performed, is on the .vcs folder.
    It is NOT meant to be used on its own.
    """
    def __init__(self, path=".", force=False):
        self._worktree = os.path.realpath(path)
        self._vcsdir = os.path.join(self._worktree, '.vcs')
        self._config = configparser.ConfigParser()

        self._perform_worktree_checks()

        if force:
            self._create_vcs_repo()
            self._init_non_config_vcs_files()
            self._init_default_config()

        self._perform_vcs_checks()
        self._perform_config_checks()

    def _create_vcs_repo(self):
        make_mode = True

        os.makedirs(self._vcsdir)

        self._obtain_file_in_vcs("description", mkdir=make_mode)
        self._obtain_file_in_vcs("config", mkdir=make_mode)
        self._obtain_file_in_vcs("HEAD", mkdir=make_mode)

        self._obtain_dir_in_vcs("branches", mkdir=make_mode)
        self._obtain_dir_in_vcs("objects", mkdir=make_mode)
        self._obtain_dir_in_vcs("refs", "tags", mkdir=make_mode)
        self._obtain_dir_in_vcs("refs", "heads", mkdir=make_mode)

    # NOTE: Repo initializers
    def _init_default_config(self):
        self._config.add_section("core")
        self._config.set("core", "repositoryformatversion", "0")
        self._config.set("core", "filemode", "false")
        self._config.set("core", "bare", "false")

        with open(str(self._get_path_in_vcs("config")), "w") as fp:
            self._config.write(fp)

    def _init_non_config_vcs_files(self):
        with open(str(self._get_path_in_vcs("description")), "w") as fp:
            fp.write("Unnamed repository; edit this file 'description' to name the repository.\n")

        with open(str(self._get_path_in_vcs("HEAD")), "w") as fp:
            fp.write("ref: refs/heads/master\n")

    # NOTE: Repo sanity checkers
    def _perform_worktree_checks(self):
        self._is_path_ill_formed(self._worktree)

        if os.path.exists(self._vcsdir):
            raise Exception(f"Worktree can NOT have {self._vcsdir}.")

    def _perform_vcs_checks(self):
        self._is_path_ill_formed(self._vcsdir)

        is_dir = False
        self._is_path_ill_formed(self._get_path_in_vcs("description"), is_dir=is_dir)
        self._is_path_ill_formed(self._get_path_in_vcs("config"), is_dir=is_dir)
        self._is_path_ill_formed(self._get_path_in_vcs("HEAD"), is_dir=is_dir)

        is_dir = True
        self._is_path_ill_formed(self._get_path_in_vcs("branches"), is_dir=is_dir)
        self._is_path_ill_formed(self._get_path_in_vcs("objects"), is_dir=is_dir)
        self._is_path_ill_formed(self._get_path_in_vcs("refs", "tags"), is_dir=is_dir)
        self._is_path_ill_formed(self._get_path_in_vcs("refs", "heads"), is_dir=is_dir)

    def _perform_config_checks(self):
        config_path = self._get_path_in_vcs("config");
        self._is_path_ill_formed(config_path, is_dir=False);

        self._config.read([config_path])

        version = int(self._config.get("core", "repositoryformatversion"))
        if version != 0:
            raise Exception(f"Unsupported repo format version: {version}")

    # NOTE: File-System Helpers
    def _get_path_in_vcs(self, *path):
        return os.path.join(self._vcsdir, *path)

    def _is_path_ill_formed(self, path, is_dir=True):
        if not os.path.exists(path):
            raise Exception(f"{path} does NOT exist.")

        if is_dir and not os.path.isdir(path):
            raise Exception(f"{path} is NOT a directory.")

        if not is_dir and not os.path.isfile(path):
            raise Exception(f"{path} is NOT a file.")

        return path

    def _obtain_file_in_vcs(self, *path, mkdir=False):
        file_path = self._get_path_in_vcs(*path)

        if len(path) > 2 and (not self._obtain_dir_in_vcs(*path[:-1], mkdir)):
            raise Exception(f"{file_path} is ill-formed.")

        if not mkdir:
            return None

        with open(file=str(file_path), mode='w') as fp:
            pass

        return file_path

    def _obtain_dir_in_vcs(self, *path, mkdir=False):
        dir_path = self._get_path_in_vcs(*path)

        if os.path.exists(dir_path):
            if not os.path.isdir(dir_path):
                raise Exception(f"{dir_path} is ill-formed.")
            return dir_path

        if mkdir:
            os.makedirs(dir_path)
            return dir_path

        return None

# NOTE: alongside considering similarity
def find_vcs_repo(path=".", required=True):
    path = os.path.realpath(path)

    if os.path.isdir(os.path.join(path, ".vcs")):
        return VersionControlRepo(path)

    parent = os.path.realpath(os.path.join(path, ".."))
    if path == parent:
        if required:
            raise Exception(f"Did NOT find a .vcs repo")
        return None
    
    return find_vcs_repo(parent, required)
