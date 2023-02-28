# Architecture Notes

PulseHarbor runs in three stages:
1. feeds: whichever alias I choose supplies fake block snapshots with only the fields I care about for the moment (block, event, symbol, amount).
2. extractor: replays the stream, tags each record with the alias, and keeps a wearable `review` column so I can leave manual notes without touching a real DB.
3. exporter: saves the tagged payloads as JSON so I can open them later in whatever viewer strikes my interest.

The next step is to add a CLI flag that switches between `runs/` and `dryrun/` outputs while recording some logging statements. Then I will look into how to layer in a simple SQLite cache for deduping events between sessions.
