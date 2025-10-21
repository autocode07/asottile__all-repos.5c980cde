import collections

from all_repos import autofix_lib


Settings = collections.namedtuple('Settings', ())


def push(settings: Settings, branch_name: str) -> None:
    """TODO: Implement this function"""
    autofix_lib.run('git', 'push', 'origin', branch_name)
