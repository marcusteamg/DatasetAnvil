"""Lightweight CLI helpers for AtlasSynth management."""

import json
from pathlib import Path
from typing import List

from src.fragment_builder import Fragment, build_fragment
from src.session import Collector


def load_fragments(path: Path) -> List[Fragment]:
    """Load fragments from a json file."""
    with path.open() as reader:
        raw = json.load(reader)
    return [Fragment(**item) for item in raw]


def entry(path: str) -> None:
    fragments = load_fragments(Path(path))
    collector = Collector(theme="evening-muses")
    for fragment in fragments:
        collector.add_fragment(fragment)
    print(collector.log[-1])
    print(f"Session summary: {collector.log[0]}")
