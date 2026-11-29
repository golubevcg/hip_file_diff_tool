"""
Qt compatibility helpers.

Houdini ships an old Qt.py (hutil.Qt 1.2.3) that only exposes QAction under
QtWidgets, where Qt5 keeps it. In Qt6 (PySide6, Houdini 21+) QAction moved to
QtGui, so hutil.Qt exposes it nowhere and we import it from PySide6 directly.
"""
try:
    from hutil.Qt.QtWidgets import QAction  # Qt5 / PySide2 (Houdini 19.5-20.5)
except ImportError:
    from PySide6.QtGui import QAction  # Qt6 / PySide6 (Houdini 21+)

from hutil.Qt.QtCore import qVersion

IS_QT6 = int(qVersion().split(".")[0]) >= 6


def exec_compat(obj, *args):
    """Call exec() on Qt6 and exec_() on Qt5, avoiding Qt6 deprecation warnings."""
    if IS_QT6:
        return obj.exec(*args)
    return obj.exec_(*args)


__all__ = ["QAction", "IS_QT6", "exec_compat"]
