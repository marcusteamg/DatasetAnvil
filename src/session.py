"""Session helpers that marry fragments in AtlasSynth."""
from datetime import datetime
from typing import List

from .fragment_builder import Fragment


class Collector:
    def __init__(self, theme: str) -> None:
        self.theme = theme
        self.fragments: List[Fragment] = []
        self.log: List[str] = []

    def add_fragment(self, fragment: Fragment) -> None:
        self.fragments.append(fragment)
        self.log.append(f"{datetime.utcnow().isoformat()} - added {fragment.title}")


class SynthSession:
    def __init__(self, collectors: List[Collector]) -> None:
        self.collectors = collectors
        self.notes: List[str] = []

    def summarize(self) -> str:
        """Return a quick summary for journaling."""
        themes = ", ".join(coll.theme for coll in self.collectors)
        return f"Synth session covering {themes} with {len(self.collectors)} collector(s)."
