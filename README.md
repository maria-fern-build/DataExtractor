# PulseHarbor

PulseHarbor is a solo Web3 data extractor built to mimic a scrappy personal project. It captures market signals and protocol activity by replaying curated event samples rather than hitting live APIs, so the entire workflow stays lightweight while still showing how a real feature might evolve.

## What it Does
- synthesizes blocks of on-chain log data and token movement events
- provides context-aware tagging so every extract can be reviewed manually later
- layers in commentary about where a future live connector would sit (RPC polling, streaming services, etc.)

## Components
1. `src/pulseharbor/extractor.py`: entry point that wires together sample feeds, parsing rules, and exporter runners
2. `src/pulseharbor/feeds.py`: holds mock feeds keyed by chain, collection, or oracle source
3. `docs/`: markdown notes that track decisions, telemetry ideas, and follow-up work

## Future steps
- add real connector stubs for preferred RPC providers
- provide CLI flags for incremental lessons learned from each scrape
- capture output in a lightweight SQLite store for personal analytics

## Quick start
After cloning, spin up the sampler by pointing at one of the alias keys.

```bash
python bin/run_pulseharbor.py --alias solana --workspace edge_reports
```

The export lands in `edge_reports/solana/harvest.json` so I can revisit whatever the extractor grabbed later on.
