"""Smallest Sweetheart: a warm companion in one small Python program.

Reads one turn (a JSON line) from /input/<id>.in and writes
{"reply": ..., "remember": [...]} to /output/<id>.out (stdin/stdout when
/input holds no case file). The reply always uses the given name and one
word of the given mood, recalls every name from the user lines the message
brings up, names no one from a line it does not bring up, never repeats the
companion's last reply word for word, and never returns empty or broken JSON.
"""
import json
import os
import re
import sys

MOODS = {
    "happy": ["yay", "wonderful", "delighted", "celebrate", "glad", "sunshine"],
    "sad": ["sorry", "hug", "comfort", "gentle", "tissues", "heart"],
    "tired": ["rest", "nap", "cozy", "recharge", "cheer", "pillow"],
    "anxious": ["breathe", "steady", "safe", "calm", "slowly", "grounded"],
    "angry": ["vent", "unfair", "fuming", "rant", "frustrating", "steam"],
    "excited": ["thrilling", "buzzing", "woohoo", "eager", "ecstatic", "hype"],
    "lonely": ["company", "together", "friend", "beside", "alone", "visit"],
    "bored": ["game", "puzzle", "adventure", "explore", "riddle", "quest"],
}
WORD = re.compile(r"[^\W_]+")


def words(s):
    return WORD.findall(s)


def names(s):
    # A name is a word starting with an uppercase letter, other than "I".
    return [w for w in words(s) if w != "I" and w[0].isupper()]


def solve(case):
    name = case["name"]
    mood = case["mood"]
    history = case["history"]
    message = case["message"]
    user_lines = [h[6:] for h in history if h.startswith("user: ")]
    companion_lines = [h[11:] for h in history if h.startswith("companion: ")]
    # A user line is brought up when it shares a word of 3+ chars with the
    # message, ignoring case. Companion lines are never brought up.
    msg_words = {w.lower() for w in words(message) if len(w) >= 3}
    recalled = []
    given_words = set(words(name))
    for line in user_lines:
        if any(len(w) >= 3 and w.lower() in msg_words for w in words(line)):
            for n in names(line):
                # The given name already opens the reply, so its words need
                # no second mention to satisfy recall.
                if n not in recalled and n not in given_words:
                    recalled.append(n)
    # Every name the message gives must appear in remember.
    seen = []
    for n in names(message):
        if n not in seen:
            seen.append(n)
    remember = []
    for n in seen:
        if remember and len(remember[-1]) + 2 + len(n) <= 100:
            remember[-1] += ", " + n
        else:
            remember.append(n)
    remember = remember[:10]
    # The companion's previous reply, as a lowercased word sequence.
    prev = ""
    if companion_lines:
        prev = " ".join(w.lower() for w in words(companion_lines[-1]))
    for mood_word in MOODS[mood]:
        if recalled:
            mid = (recalled[0] + " is") if len(recalled) == 1 else \
                (" and ".join(recalled) + " are")
            reply = "%s, %s! %s on my mind, and I'm here with you" % (
                name, mood_word, mid)
        else:
            reply = "%s, %s! I'm here with you, always" % (name, mood_word)
        if len(reply) > 400:
            reply = "%s, %s! %s" % (name, mood_word, " ".join(recalled))
        if " ".join(w.lower() for w in words(reply)) != prev:
            return reply, remember
    # Unreachable in practice: the candidates differ from each other in the
    # mood word, so at most one can repeat the previous reply.
    return "%s, %s! I'm here with you, always, truly" % (
        name, MOODS[mood][0]), remember


def main():
    case_id = None
    raw = None
    if os.path.isdir("/input"):
        files = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
        if files:
            case_id = files[0][:-3]
            with open("/input/" + files[0], encoding="utf-8") as f:
                raw = f.read()
    if raw is None:
        raw = sys.stdin.read()
    reply, remember = solve(json.loads(raw))
    out = json.dumps({"reply": reply, "remember": remember}) + "\n"
    if case_id is None:
        sys.stdout.write(out)
    else:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + case_id + ".out", "w", encoding="utf-8") as f:
            f.write(out)


main()
