# reader_toggle.py - go to the feed reader's session, or back from it.
#
# Bound to ctrl+a>ctrl+r in mux.conf, as `kitten reader_toggle.py`. Pressed in
# the reader (the window reader.kitty-session tags dev_role=reader) it is
# `goto_session -1`, the session the key was pressed from; anywhere else it is
# goto_session on that file, which starts vimreader if it isn't running.
#
# Two `map` lines would say the same, the second with --when-focus-on, and were
# tried. kitty never ran the second: among the mappings that begin with one key
# (here every ctrl+a>… in mux.conf) it keeps only those whose --when-focus-on
# is the same as the first's, so a conditional one under a prefix that has
# unconditional ones is dropped (measured in 0.51.1: matching_key_actions
# returned the plain mapping with the reader's window focused and matched).
# ctrl+slash in Claude's tab works because it is one key, not a sequence.
#
# A no_ui kitten runs inside kitty, so it asks the focused window directly.

import os

from kittens.tui.handler import result_handler
from kitty.boss import Boss

SESSION = "~/.config/kitty/reader.kitty-session"


def main(args: list[str]) -> None:
    pass


@result_handler(no_ui=True)
def handle_result(args: list[str], answer: str, target_window_id: int, boss: Boss) -> None:
    w = boss.active_window
    in_reader = w is not None and w.user_vars.get("dev_role") == "reader"
    boss.goto_session("-1" if in_reader else os.path.expanduser(SESSION))
