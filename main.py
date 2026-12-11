# Orbit diary, final page: a two-star notice pinned to a widening gap.
# Brevity is the whole review style up here; the drift supplies the rest.
from pathlib import Path

# Three shards of moonlight, glued in order: score, retreat, delusion.
score_shard = "2 stars. I recede 3.8 cm yearly — "
retreat_shard = "history's slowest breakup — yet Earth watches me shrink "
delusion_shard = "and insists I have never been more faithful."
far_side_verdict = score_shard + retreat_shard + delusion_shard

# Eclipse check: nothing spills onto a second line, nothing overflows.
assert "\n" not in far_side_verdict, "one line only, says the far side"
assert 1 <= len(far_side_verdict) <= 140, "verdict escaped its crater"

# Leave the note where Earth will find it, with no soft newline after.
earth_doorstep = Path("/output/entry.txt")
earth_doorstep.parent.mkdir(parents=True, exist_ok=True)
earth_doorstep.write_text(far_side_verdict, encoding="utf-8")
