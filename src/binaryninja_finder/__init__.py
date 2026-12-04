from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path


def _user_dir() -> Path:
    bn_user_dir = os.environ.get("BN_USER_DIRECTORY")
    if bn_user_dir:
        return Path(bn_user_dir)
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / "Binary Ninja"
    if sys.platform == "win32":
        appdata = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
        return Path(appdata) / "Binary Ninja"
    return Path.home() / ".binaryninja"


def _common_paths() -> list[Path]:
    if sys.platform == "linux":
        return [
            Path("/opt/binaryninja/python"),
            Path.home() / "binaryninja" / "python",
        ]
    if sys.platform == "darwin":
        return [Path("/Applications/Binary Ninja.app/Contents/Resources/python")]
    if sys.platform == "win32":
        paths = [Path("C:/Program Files/Vector35/BinaryNinja/python")]
        local_appdata = os.environ.get("LOCALAPPDATA")
        if local_appdata:
            paths.append(Path(local_appdata) / "Vector35" / "BinaryNinja" / "python")
        return paths
    return []


def _python_dir(install_dir: Path) -> Path:
    if sys.platform == "darwin":
        # Binary Ninja records the executable directory in lastrun.
        if install_dir.parts[-2:] == ("Contents", "MacOS"):
            install_dir = install_dir.parent.parent
        return install_dir / "Contents" / "Resources" / "python"
    return install_dir / "python"


def _find_binary_ninja(*, validate: bool = True) -> Path | None:
    """Find the Binary Ninja Python API directory."""
    env_install = os.environ.get("BN_INSTALL_DIR")
    if env_install:
        path = _python_dir(Path(env_install))
        if not validate or (path / "binaryninja" / "__init__.py").is_file():
            return path

    try:
        last_run = (_user_dir() / "lastrun").read_text().strip()
        if last_run and "\0" not in last_run:
            path = _python_dir(Path(last_run))
            if not validate or (path / "binaryninja" / "__init__.py").is_file():
                return path
    except (OSError, UnicodeDecodeError):
        pass

    for path in _common_paths():
        if (path / "binaryninja" / "__init__.py").is_file():
            return path

    return None


def _setup() -> None:
    spec = importlib.util.find_spec("binaryninja")
    # An unimported namespace package has no loader and can yield to the SDK.
    if spec is not None and spec.loader is not None:
        return
    if (path := _find_binary_ninja()) is not None:
        sys.path.append(str(path.absolute()))
