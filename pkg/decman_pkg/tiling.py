import os
import subprocess

import decman
import decman_utils.common
from decman.plugins import aur, pacman

from ._common import user


def _frag_target(path: str):
    return os.path.join(user.config_source_dir, f"config/fragments/{path}")


class NiriConfig(decman.Module):
    """Additional packages for configuring tiling GUI experience"""

    def __init__(self):
        super().__init__("gui-tile")

    @pacman.packages
    def theming(self):
        deps = {"kde-gtk-config"}
        deps |= {"nwg-look"}
        return deps

    @aur.packages
    def aur_packages(self) -> set[str]:
        return {"wlr-which-key"}

    def files(self) -> dict[str, decman.File]:
        return {**self.completion_files}

    @property
    def completion_files(self) -> dict[str, decman.File]:
        return {
            os.path.join(user.share_path, "zsh/site-functions/_niri"): decman.File(
                content=subprocess.check_output(
                    ["niri", "completions", "zsh"], user=user.username
                ).decode("utf-8"),
                owner=user.username,
            ),
            os.path.join(user.share_path, "zsh/site-functions/_noctalia"): decman.File(
                content=subprocess.check_output(
                    ["noctalia", "completions", "zsh"], user=user.username
                ).decode("utf-8"),
                owner=user.username,
            ),
        }
