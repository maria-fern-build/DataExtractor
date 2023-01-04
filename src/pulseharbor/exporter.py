from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable


class Exporter:
    """Simple writer that captures what a future pipeline would persist."""

    def __init__(self, workspace: Path | str) -> None:
        self.workspace = Path(workspace)
        self.workspace.mkdir(parents=True, exist_ok=True)

    def save(self, records: Iterable[dict]) -> Path:
        destination = self.workspace / "harvest.json"
        with open(destination, "w", encoding="utf-8") as handle:
            json.dump(list(records), handle, indent=2)
        return destination
