#!/usr/bin/env python3
"""Zero-dependency Python loader for Rendered Fits CC BY 4.0 open fashion sizing datasets.

Works with Python 3.9+ standard library only (csv/json). Optional pyarrow/pandas
support is available via load_parquet() when installed.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

DATA_DIR = Path(__file__).resolve().parent / "data"


def list_datasets() -> List[Dict[str, Any]]:
    """Return metadata for every dataset in data/manifest.json."""
    manifest = json.loads((DATA_DIR / "manifest.json").read_text(encoding="utf-8"))
    return list(manifest.get("tables", []))


def load_dataset(dataset_id: str, as_json: bool = True) -> Any:
    """Load a dataset by ID from data/<id>.json (typed rows + metadata) or data/<id>.csv."""
    if as_json:
        p = DATA_DIR / f"{dataset_id}.json"
        if not p.exists():
            raise FileNotFoundError(f"Dataset JSON not found: {p}")
        return json.loads(p.read_text(encoding="utf-8"))
    p = DATA_DIR / f"{dataset_id}.csv"
    if not p.exists():
        raise FileNotFoundError(f"Dataset CSV not found: {p}")
    with p.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def load_parquet(dataset_id: str) -> Any:
    """Load data/<id>.parquet using pyarrow (optional dependency)."""
    import pyarrow.parquet as pq  # type: ignore

    p = DATA_DIR / f"{dataset_id}.parquet"
    if not p.exists():
        raise FileNotFoundError(f"Dataset Parquet not found: {p}")
    return pq.read_table(p)


def load_statistics() -> List[Dict[str, Any]]:
    """Return all bundled Rendered Fits original sizing statistics with citations."""
    return list(load_dataset("statistics")["rows"])


def citation(dataset_id: str) -> str:
    """Return the canonical citation for a dataset."""
    ds = load_dataset(dataset_id)
    return str(ds.get("citation") or f"Rendered Fits (2026). {ds['title']}. {ds['source_url']}")


def _self_check() -> int:
    tables = list_datasets()
    assert len(tables) >= 6, f"Expected >= 6 tables, got {len(tables)}"
    for item in tables:
        ds = load_dataset(item["id"], as_json=True)
        csv_rows = load_dataset(item["id"], as_json=False)
        assert len(ds["rows"]) == item["rows"] == len(csv_rows), f"Row mismatch in {item['id']}"
        assert ds["licence"] == "CC BY 4.0", f"Unexpected licence in {item['id']}"
    stats = load_statistics()
    assert len(stats) >= 20, f"Expected >= 20 statistics, got {len(stats)}"
    print(f"loader.py check PASS: {len(tables)} datasets verified ({sum(t['rows'] for t in tables)} total rows).")
    return 0


if __name__ == "__main__":
    if "--check" in sys.argv:
        raise SystemExit(_self_check())
    for t in list_datasets():
        print(f"{t['id']:42s} rows={t['rows']:6d}  doi={t.get('doi') or '-'}")
