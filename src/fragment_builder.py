"""Utilities to capture and structure fragments for AtlasSynth."""

from dataclasses import dataclass, field
from typing import List, Dict
import json


@dataclass
class Fragment:
    title: str
    mood: str
    tags: List[str]
    note: str
    source: Dict[str, str] = field(default_factory=dict)


def build_fragment(title: str, mood: str, note: str, tags: List[str], source: Dict[str, str]) -> Fragment:
    """Create a Fragment, ensuring tags are normalized."""
    normalized_tags = sorted({tag.strip().lower() for tag in tags if tag.strip()})
    return Fragment(title=title, mood=mood.strip(), tags=normalized_tags, note=note.strip(), source=source)


def dump_fragments(fragments: List[Fragment]) -> str:
    """Serialize fragments to a readable JSON line list."""
    return json.dumps([fragment.__dict__ for fragment in fragments], indent=2, ensure_ascii=False)
