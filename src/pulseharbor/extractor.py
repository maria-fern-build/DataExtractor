from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence


@dataclass
class ExtractorConfig:
    """Settings that could later be swapped for live RPC guards."""

    feed_alias: str = "nebula-sort"
    review_notes: Sequence[str] = ()


class Extractor:
    """Runs a gentle pass over sample feeds and tags the output."""

    def __init__(self, config: ExtractorConfig, feed: Iterable[dict]) -> None:
        self.config = config
        self.feed = list(feed)

    def run(self) -> list[dict]:
        tagged = []
        for event in self.feed:
            tagged_event = self._tag_event(event)
            tagged.append(tagged_event)
        return tagged

    def _tag_event(self, event: dict) -> dict:
        tagged = {
            **event,
            "feed_alias": self.config.feed_alias,
            "review": self.config.review_notes,
        }
        # future addition: scoring heuristics and metadata scraping
        return tagged
