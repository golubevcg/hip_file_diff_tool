The Houdini Hipfile Diff Tool, a difference viewer tailored for Houdini project files, run with Houdini's hython.

This tool offers dual-view comparisons, visual indicators for changes, synchronized navigation, and a search feature. It's designed to streamline the process of tracking changes in Houdini projects. It is very similar to the git diff tool in a way, but it allows you to have a node tree view difference.

![difftool_schreenshot](readme_images/difftool.png)

**Supported Houdini versions:** 19.5 through 22. The UI uses Houdini's `hutil.Qt` wrapper, with a small shim in `ui/qt_compat.py` for classes that moved between Qt5 and Qt6, so it works with both PySide2 (Houdini 19.5–20.5) and PySide6 (Houdini 21+). Tested with Houdini 20.5.370, 21.0.631 and 22.0.368.

Given its reliance on Houdini libraries, ensure you launch this tool using Houdini's own Python interpreter, hython, bundled with each Houdini release. Typically, you can locate it at: ".../Side Effects Software/Houdini <version>/bin/hython.exe".

![difftool_gif](readme_images/hip_file_diff_tool_preview2.gif)

To get started:
1. Clone the repository: git clone https://github.com/golubevcg/hip_file_diff_tool
2. Navigate to the repository folder and initiate the tool with Houdini's hython:

```console
".../Side Effects Software/Houdini <version>/bin/hython.exe" .../hip_file_diff_tool/main.py
```

 (Ensure you replace '...' and '<version>' with the full path to hython and main.py, e.g. "Houdini 19.5.368" or "Houdini 22.0.xxx")

For unit testing, execute:
hython.exe -m unittest discover -p 'test*.py'
from the repository's root directory.

Some additional articles about the tool's functionality can be found on my website:<br />
[Comparing Hipfiles in Houdini: The Diff Tool](https://golubevcg.com/post/comparing_hipfiles_in_houdini:_the_diff_tool)<br />
[What's New in Hipfile Diff Tool v1.1 Update](https://golubevcg.com/post/what's_new_in_my_hipfile_diff_tool_v1.1_update)<br />
