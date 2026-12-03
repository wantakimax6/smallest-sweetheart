# Smallest Sweetheart — Under 16 KB

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/wantakimax6/smallest-sweetheart/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/wantakimax6/smallest-sweetheart/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Entry for the [make.fun bounty **Smallest Sweetheart, Under 16 KB**](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0):
one offline Python 3.13 program that answers a conversation turn with warmth
and memory, in as few bytes as possible.

## How it works

`main.py` (standard library only) reads one turn — a JSON line with the
user's `name`, `mood`, earlier `history` and new `message` — from
`/input/<id>.in` and writes `{"reply": ..., "remember": [...]}` to
`/output/<id>.out` (stdin/stdout when `/input` holds no case file).

The reply always uses the given name and one word of the given mood's list,
recalls every name from the earlier user lines the new message brings up,
names no one from a line it does not bring up, never repeats the companion's
last reply word for word, and never returns empty text or broken JSON.

## Try it

```sh
echo '{"name":"Ana","mood":"happy","history":["user: my cat Miso hid under the bed"],"message":"the cat is hiding again"}' | python3 main.py
# {"reply": "Ana, yay! Miso is on my mind, and I'm here with you", "remember": []}
```
