"""Core file finder module.

Recursively traverse directories and yield paths of files that match target
extensions while excluding files matching given glob patterns.
"""

import fnmatch
import os
from collections.abc import Iterable
from pathlib import Path


def find_files(
    root: str | Path,
    extensions: Iterable[str] | None = None,
    exclude_patterns: Iterable[str] | None = None,
) -> list[str]:
    """Return sorted absolute paths of files under *root* that match *extensions*
    and do **not** match any *exclude_pattern*.

    Parameters
    ----------
    root:
        Directory to start traversal from (inclusive).
    extensions:
        File extensions to require (e.g. ``["md", "txt"]``).  Defaults to common
        text/markdown extensions when omitted.
    exclude_patterns:
        Glob-style patterns (e.g. ``"*.tmp"``) to skip entirely.

    Returns
    -------
        Sorted list of absolute file paths found.
    """
    root_path = Path(root)
    if not root_path.is_dir():
        return []

    # Determine which file extensions to match.  Normalise to lower‑case and ensure a leading dot.
    if extensions is None:
        matched_extensions = {".md", ".txt", ".rst", ".csv", ".json", ".yaml", ".yml"}
    else:
        matched_extensions = {
            (ext if ext.startswith('.') else f".{ext}").lower()
            for ext in extensions
        }

    result: list[str] = []
    for dirpath, _dirnames, filenames in os.walk(str(root_path)):
        for filename in filenames:
            full_path = os.path.join(dirpath, filename)
            base_name = os.path.basename(full_path)

            ext_lower = os.path.splitext(filename)[1].lower()
            ext_match = bool(ext_lower in matched_extensions)

            excluded = any(fnmatch.fnmatch(base_name, pat) for pat in (exclude_patterns or []))

            if ext_match and not excluded:
                result.append(str(full_path))

    result.sort()
    return result
