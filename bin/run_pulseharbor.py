"""Small runner that wires the extractor, feeds, and exporter together."""
from __future__ import annotations

import argparse
from pathlib import Path

from pulseharbor.extractor import Extractor, ExtractorConfig
from pulseharbor.exporter import Exporter
from pulseharbor.feeds import get_feed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a mock PulseHarbor harvest.")
    parser.add_argument("--alias", default="ethereum", help="Sample feed alias")
    parser.add_argument("--workspace", default="runs", help="Where to dump the JSON")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    config = ExtractorConfig(feed_alias=args.alias, review_notes=("evening scratch",))
    feed = get_feed(args.alias)
    extractor = Extractor(config, feed)

    exporter = Exporter(Path(args.workspace) / args.alias)
    records = extractor.run()
    destination = exporter.save(records)

    print(f"PulseHarbor captured {len(records)} tagged events in {destination}")


if __name__ == "__main__":
    main()
