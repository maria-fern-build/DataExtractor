"""Simple checks that the mock extractor path stays sane."""
from pulseharbor.extractor import Extractor, ExtractorConfig
from pulseharbor.feeds import get_feed


def test_extractor_tags_feed_alias() -> None:
    feed = get_feed("solana")
    config = ExtractorConfig(feed_alias="solana", review_notes=("quick check",))
    extractor = Extractor(config, feed)
    tagged = extractor.run()

    assert tagged, "feed should emit events"
    for record in tagged:
        assert record["feed_alias"] == "solana"
        assert record["review"] == config.review_notes
        assert "symbol" in record
