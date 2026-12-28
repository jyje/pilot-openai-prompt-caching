"""Run the same offline cells as Jupyter, even in environments without kernel sockets."""

from pathlib import Path

import nbformat


def test_offline_notebook(monkeypatch, capsys):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    (path,) = Path("notebooks").glob("*.ipynb")
    book = nbformat.read(path, as_version=4)
    nbformat.validate(book)
    namespace = {}
    for cell in book.cells:
        if cell.cell_type == "code" and "offline" in cell.metadata.get("tags", []):
            exec(compile(cell.source, str(path), "exec"), namespace)  # noqa: S102
    assert namespace["LIVE"] is False
    assert "모의" in capsys.readouterr().out
