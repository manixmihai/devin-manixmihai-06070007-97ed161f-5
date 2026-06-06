"""Comprehensive tests for file_helpers module."""

from pathlib import Path

import pytest

from src.utils.file_helpers import (
    ensure_directory,
    file_checksum,
    file_size_human,
    list_files,
    read_csv,
    read_json,
    safe_filename,
    write_csv,
    write_json,
)


@pytest.fixture()
def tmp_dir(tmp_path: Path) -> Path:
    return tmp_path


class TestReadWriteJson:
    def test_round_trip(self, tmp_dir: Path):
        data = {"key": "value", "num": 42, "nested": {"a": [1, 2, 3]}}
        path = tmp_dir / "test.json"
        write_json(path, data)
        result = read_json(path)
        assert result == data

    def test_custom_indent(self, tmp_dir: Path):
        path = tmp_dir / "indent.json"
        write_json(path, {"a": 1}, indent=4)
        raw = path.read_text()
        assert '    "a"' in raw

    def test_read_nonexistent_raises(self, tmp_dir: Path):
        with pytest.raises(FileNotFoundError):
            read_json(tmp_dir / "missing.json")


class TestReadWriteCsv:
    def test_round_trip(self, tmp_dir: Path):
        rows = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        path = tmp_dir / "test.csv"
        write_csv(path, rows)
        result = read_csv(path)
        assert result == rows

    def test_custom_fieldnames(self, tmp_dir: Path):
        rows = [{"b": "2", "a": "1"}]
        path = tmp_dir / "ordered.csv"
        write_csv(path, rows, fieldnames=["a", "b"])
        content = path.read_text()
        assert content.startswith("a,b")

    def test_write_empty_rows(self, tmp_dir: Path):
        path = tmp_dir / "empty.csv"
        write_csv(path, [])
        assert not path.exists()


class TestFileChecksum:
    def test_sha256(self, tmp_dir: Path):
        path = tmp_dir / "hello.txt"
        path.write_text("hello")
        digest = file_checksum(path, "sha256")
        assert len(digest) == 64
        assert digest == file_checksum(path, "sha256")

    def test_md5(self, tmp_dir: Path):
        path = tmp_dir / "hello.txt"
        path.write_text("hello")
        digest = file_checksum(path, "md5")
        assert len(digest) == 32


class TestEnsureDirectory:
    def test_creates_directory(self, tmp_dir: Path):
        target = tmp_dir / "a" / "b" / "c"
        result = ensure_directory(target)
        assert target.is_dir()
        assert result == target

    def test_existing_directory(self, tmp_dir: Path):
        result = ensure_directory(tmp_dir)
        assert result == tmp_dir


class TestListFiles:
    def test_flat_listing(self, tmp_dir: Path):
        (tmp_dir / "a.txt").write_text("a")
        (tmp_dir / "b.py").write_text("b")
        files = list_files(tmp_dir, "*.txt")
        assert len(files) == 1
        assert files[0].name == "a.txt"

    def test_recursive(self, tmp_dir: Path):
        sub = tmp_dir / "sub"
        sub.mkdir()
        (tmp_dir / "top.py").write_text("")
        (sub / "deep.py").write_text("")
        files = list_files(tmp_dir, "*.py", recursive=True)
        assert len(files) == 2

    def test_missing_directory_raises(self, tmp_dir: Path):
        with pytest.raises(FileNotFoundError):
            list_files(tmp_dir / "nope")


class TestFileSizeHuman:
    def test_bytes(self, tmp_dir: Path):
        path = tmp_dir / "small.bin"
        path.write_bytes(b"x" * 500)
        assert "500.0 B" == file_size_human(path)

    def test_kilobytes(self, tmp_dir: Path):
        path = tmp_dir / "medium.bin"
        path.write_bytes(b"x" * 2048)
        assert "KB" in file_size_human(path)


class TestSafeFilename:
    def test_normal_name(self):
        assert safe_filename("report.pdf") == "report.pdf"

    def test_strips_special_chars(self):
        assert safe_filename("file<>name?.txt") == "filename.txt"

    def test_empty_becomes_unnamed(self):
        assert safe_filename("") == "unnamed"
        assert safe_filename("!!!") == "unnamed"

    def test_preserves_allowed_chars(self):
        assert safe_filename("my file (1).txt") == "my file (1).txt"
