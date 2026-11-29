Changelog
=========

Version 1.2 (29 Nov 2026)
--------------
* Add Houdini 21/22 (PySide6) support while keeping PySide2 compatibility
* Add ui/qt_compat.py: QAction import fallback
  (Houdini's bundled Qt.py doesn't expose QAction under Qt6), plus IS_QT6 and exec_compat()
* Use QCheckBox.toggled instead of checkStateChanged (Qt 6.7+ only)
* Replace QPalette.Background (removed in Qt6) with QPalette.Window
* Skip deprecated high-DPI attributes on Qt6
* Fix ItemState enum for Python 3.13 (auto() after None)
* README: generic hython path, supported/tested versions
* Tested in Houdini 20.5.370 (PySide2), 21.0.631 and 22.0.368 (PySide6).

Version 1.1 (07 Jan 2024)
--------------
* Added per node input connections for diff;
* Added support for per node userDataDict diff (if there are any);
* New window with string diff for longer strings, like scripts or dicts;
* Added option to share a link to a specific node or string diff window with environment variable setup for studio workflows
(you can specify the environment variable with the path to Houdini's hython to launch tool);
* Show only edited now checked by default;
* Significant improvements and refactorings of the API;
* Improvements in API unit testing coverage.

Version 1.0 (17 Sep 2023)
------------------------
* Initial release


History
-------
The project was started in September 2023 by Andrew Golubev.