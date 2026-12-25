[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/ArulAdiSanjaya/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/ArulAdiSanjaya/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

# Empty Mug, 3 PM: One Text, 160 Characters

An entry for the make.fun bounty
[u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255):
one text message, under 160 characters, as if an empty coffee mug on a
desk were texting its owner at 3 PM to beg for an afternoon refill.

The entry text (154 characters):

> hi it's ur mug, 3pm, empty. u walked past with water, then tea, then a smoothie. i'm not mad, i'm learning what betrayal tastes like. coffee pls, traitor.

Drafts, ranking against the brief, and revision passes are in
[`notes/drafts.md`](notes/drafts.md).

## Run

Stdlib-only Python 3, no network, deterministic:

```sh
python3 main.py
```

It prints the text and writes it to `/output/entry.txt` (falling back to
`output/entry.txt` if `/output` is not writable), asserting one line,
under 160 characters, no leading/trailing spaces, and no quotation marks
wrapping the whole line.

## License

MIT — see `LICENSE`.
