"""Tests for docstich.finder module."""

import tempfile
from pathlib import Path

import pytest

from docstich.finder import find_files


def test_find_files_basic() -> None:
    """Test basic file finding with default extensions."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        (root / "a.md").write_text("hello")
        (root / "b.txt").write_text("world")
        (root / "c.py").write_text("print('hi')")
        (root / "subdir").mkdir()
        (root / "subdir" / "d.md").write_text("nested")

        found = find_files(root)

        assert len(found) == 3
        assert any(f.endswith("a.md") for f in found)
        assert any(f.endswith("b.txt") for f in found)
        assert any(f.endswith("subdir/d.md") for f in found)
        assert not any(f.endswith("c.py") for f in found)


def test_find_files_custom_extensions() -> None:
    """Test file finding with custom extensions."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        (root / "a.md").write_text("hello")
        (root / "b.py").write_text("print('hi')")
        (root / "c.rs").write_text("fn main() {}")

        found = find_files(root, extensions=[".py", ".rs"])

        assert len(found) == 2
        assert any(f.endswith("b.py") for f in found)
        assert any(f.endswith("c.rs") for f in found)
        assert not any(f.endswith("a.md") for f in found)


def test_find_files_exclude_patterns() -> None:
    """Test file finding with exclusion patterns."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        (root / "a.md").write_text("hello")
        (root / "b.tmp").write_text("temp")
        (root / "c.md").write_text("world")
        (root / "draft.md").write_text("draft")

        found = find_files(root, exclude_patterns=["*.tmp", "draft*"])

        assert len(found) == 2
        assert any(f.endswith("a.md") for f in found)
        assert any(f.endswith("c.md") for f in found)
        assert not any(f.endswith("b.tmp") for f in found)
        assert not any(f.endswith("draft.md") for f in found)


def test_find_files_nonexistent_root() -> None:
    """Test that non-existent root returns empty list."""
    found = find_files("/nonexistent/path/that/does/not/exist")
    assert found == []


def test_find_files_file_as_root() -> None:
    """Test that a file as root returns empty list."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        file_path = root / "a.md"
        file_path.write_text("hello")

        found = find_files(file_path)
        assert found == []


def test_find_files_empty_directory() -> None:
    """Test empty directory returns empty list."""
    with tempfile.TemporaryDirectory() as tmpdir:
        found = find_files(tmpdir)
        assert found == []


def test_find_files_hidden_files() -> None:
    """Test that hidden files are included by default (no special exclusion)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        (root / ".hidden.md").write_text("hidden")
        (root / "visible.md").write_text("visible")

        found = find_files(root)

        assert len(found) == 2
        assert any(f.endswith(".hidden.md") for f in found)
        assert any(f.endswith("visible.md") for f in found)


def test_find_files_sorted_output() -> None:
    """Test that output is sorted."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        (root / "z.md").write_text("z")
        (root / "a.md").write_text("a")
        (root / "m.md").write_text("m")

        found = find_files(root)

        assert found == sorted(found)


def test_find_files_case_insensitive_extensions() -> None:
    """Test that extension matching is case-insensitive."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        (root / "a.MD").write_text("upper")
        (root / "b.md").write_text("lower")
        (root / "c.Txt").write_text("mixed")

        found = find_files(root)

        assert len(found) == 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
