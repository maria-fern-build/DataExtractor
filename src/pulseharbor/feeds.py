from __future__ import annotations

from typing import Iterable, Mapping


SAMPLE_FEEDS: Mapping[str, list[dict]] = {
    "solana": [
        {"block": 145422, "event": "swap", "symbol": "SOL/USDC", "amount": 2300},
        {"block": 145425, "event": "mint", "symbol": "SONIC", "amount": 550},
    ],
    "ethereum": [
        {"block": 18922000, "event": "trade", "symbol": "USDC", "amount": 17200},
        {"block": 18922011, "event": "stake", "symbol": "PRISM", "amount": 880},
    ],
}


def get_feed(alias: str) -> Iterable[dict]:
    """Return the sample feed that would later map to a live RPC tag."""

    return list(SAMPLE_FEEDS.get(alias, SAMPLE_FEEDS["ethereum"]))
